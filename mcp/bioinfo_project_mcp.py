#!/usr/bin/env python3
from __future__ import annotations

import csv
import gzip
import importlib
import inspect
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

from mcp.server.fastmcp import FastMCP
import mcp.types as types


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RUN_LOG_DIR = PROJECT_ROOT / "logs" / "mcp_runs"
DEFAULT_REPORT_DIR = PROJECT_ROOT / "reports"

DEFAULT_PYTHON = shutil.which("python") or sys.executable
PYTHON_BIN = os.environ.get("BIOINFO_MCP_PYTHON", DEFAULT_PYTHON)
if not Path(PYTHON_BIN).exists():
    PYTHON_BIN = sys.executable

RSCRIPT_BIN = os.environ.get("BIOINFO_MCP_RSCRIPT") or shutil.which("Rscript") or ""

MCP_HOST = os.environ.get("BIOINFO_MCP_HOST", "127.0.0.1")
try:
    MCP_PORT = int(os.environ.get("BIOINFO_MCP_PORT", "8001"))
except ValueError:
    MCP_PORT = 8001


def _parse_allowed_roots() -> list[Path]:
    roots = [
        PROJECT_ROOT,
        PROJECT_ROOT / "data",
        PROJECT_ROOT / "logs",
        PROJECT_ROOT / "reports",
        PROJECT_ROOT / "scripts",
        Path("/tmp"),
        Path("/dev/shm"),
    ]

    raw_extra = os.environ.get("BIOINFO_MCP_ALLOWED_PATHS", "").strip()
    if raw_extra:
        for item in raw_extra.split(os.pathsep):
            if item.strip():
                roots.append(Path(item.strip()).expanduser())

    deduped: list[Path] = []
    seen: set[str] = set()
    for root in roots:
        resolved = str(root.resolve(strict=False))
        if resolved not in seen:
            deduped.append(Path(resolved))
            seen.add(resolved)
    return deduped


ALLOWED_PATHS = _parse_allowed_roots()
MCP = FastMCP("Bioinfo Project MCP", host=MCP_HOST, port=MCP_PORT)

MAX_STDOUT_CHARS = 5000
MAX_STDERR_CHARS = 2500
MAX_CHANGED_FILES = 20

_DANGEROUS_PYTHON_PATTERNS = [
    (r"\brm\s+-rf\b", "rm -rf"),
    (r"\bshutil\.rmtree\s*\(", "shutil.rmtree"),
    (r"\bos\.remove\s*\(", "os.remove"),
    (r"\bos\.unlink\s*\(", "os.unlink"),
    (r"\bos\.rmdir\s*\(", "os.rmdir"),
    (r"\bsudo\b", "sudo"),
    (r"['\"]/etc/", "access to /etc"),
]

_DANGEROUS_R_PATTERNS = [
    (r"\bunlink\s*\(", "unlink()"),
    (r"\bfile\.remove\s*\(", "file.remove()"),
    (r"\bsystem\s*\(", "system()"),
    (r"\bshell\s*\(", "shell()"),
]


def _text(message: str) -> list[types.TextContent]:
    return [types.TextContent(type="text", text=message)]


def _normalize_path(path_str: str) -> Path:
    return Path(path_str).expanduser().resolve(strict=False)


def _is_path_allowed(path: Path) -> bool:
    resolved = path.resolve(strict=False)
    return any(resolved == root or root in resolved.parents for root in ALLOWED_PATHS)


def _check_path(path_str: str, *, must_exist: bool = True, write_target: bool = False) -> tuple[Path | None, str | None]:
    path = _normalize_path(path_str)
    candidate = path if not write_target else path.parent
    if not _is_path_allowed(candidate):
        return None, f"Path not allowed: {path}. Allowed roots: {', '.join(str(root) for root in ALLOWED_PATHS)}"
    if must_exist and not path.exists():
        return None, f"Path does not exist: {path}"
    return path, None


def _truncate(text: str, limit: int) -> str:
    if len(text) <= limit:
        return text
    keep = limit // 2
    return text[:keep] + f"\n\n... [TRUNCATED {len(text) - limit} chars] ...\n\n" + text[-keep:]


def _sanitize_script_name(name: str, suffix: str) -> str:
    safe = re.sub(r"[^A-Za-z0-9._-]+", "_", name).strip("._")
    safe = safe or "analysis"
    if not safe.endswith(suffix):
        safe += suffix
    return safe


def _snapshot_dir_state(directory: Path) -> dict[str, tuple[int, int]]:
    state: dict[str, tuple[int, int]] = {}
    if not directory.exists():
        return state
    for path in directory.rglob("*"):
        if path.is_file():
            try:
                stat = path.stat()
            except OSError:
                continue
            state[str(path.relative_to(directory))] = (int(stat.st_mtime_ns), int(stat.st_size))
    return state


def _describe_changed_files(before: dict[str, tuple[int, int]], after: dict[str, tuple[int, int]]) -> list[str]:
    changed: list[str] = []
    for rel_path, after_state in after.items():
        before_state = before.get(rel_path)
        if before_state is None:
            changed.append(f"+ {rel_path}")
        elif before_state != after_state:
            changed.append(f"~ {rel_path}")
    return changed[:MAX_CHANGED_FILES]


def _check_patterns(code: str, patterns: list[tuple[str, str]]) -> list[str]:
    return [label for pattern, label in patterns if re.search(pattern, code, flags=re.IGNORECASE)]


def _infer_separator(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix == ".csv":
        return ","
    if suffix in {".tsv", ".txt"}:
        return "\t"
    try:
        sample = path.read_text(encoding="utf-8", errors="ignore")[:4096]
        return csv.Sniffer().sniff(sample, delimiters=",\t;").delimiter
    except Exception:
        return ","


def _read_tabular(path: Path, nrows: int | None = None):
    try:
        import pandas as pd
    except ImportError as exc:
        raise RuntimeError(f"pandas not available: {exc}") from exc

    if path.suffix.lower() == ".parquet":
        return pd.read_parquet(path)
    separator = _infer_separator(path)
    return pd.read_csv(path, sep=separator, nrows=nrows)


def _json_preview_frame(frame, nrows: int = 5) -> list[dict[str, Any]]:
    try:
        import pandas as pd
    except ImportError:
        return []
    preview = frame.head(nrows).copy()
    preview = preview.where(pd.notnull(preview), None)
    return preview.to_dict(orient="records")


def _python_package_version(module_name: str) -> str:
    try:
        from importlib import metadata as importlib_metadata
        return importlib_metadata.version(module_name)
    except Exception:
        try:
            module = importlib.import_module(module_name)
            module_file = getattr(module, "__file__", "") or ""
            if "site-packages" not in module_file and "dist-packages" not in module_file:
                return "stdlib or bundled"
            return "installed (version unavailable)"
        except Exception:
            return "not installed"


def _preview_lines(path: Path, start_line: int, max_lines: int) -> tuple[list[str], int]:
    lines: list[str] = []
    with path.open("r", encoding="utf-8", errors="replace") as handle:
        for idx, line in enumerate(handle, start=1):
            if idx < start_line:
                continue
            if len(lines) >= max_lines:
                break
            lines.append(f"{idx:6d} | {line.rstrip()}")
    return lines, start_line + len(lines) - 1 if lines else start_line - 1


def _resolve_dotted_attr(root: Any, dotted_name: str) -> Any:
    target = root
    for part in dotted_name.split("."):
        target = getattr(target, part)
    return target


def _summarize_directory(path: Path, max_entries: int) -> dict[str, Any]:
    entries: list[dict[str, Any]] = []
    for child in sorted(path.iterdir(), key=lambda item: item.name.lower())[:max_entries]:
        try:
            stat = child.stat()
            entries.append(
                {
                    "name": child.name,
                    "type": "directory" if child.is_dir() else "file",
                    "size_bytes": int(stat.st_size),
                }
            )
        except OSError:
            entries.append({"name": child.name, "type": "unknown"})
    return {
        "path": str(path),
        "type": "directory",
        "entries_shown": len(entries),
        "entries": entries,
    }


def _summarize_regular_file(path: Path) -> dict[str, Any]:
    try:
        stat = path.stat()
    except OSError as exc:
        return {"path": str(path), "type": "file", "error": str(exc)}

    return {
        "path": str(path),
        "type": "file",
        "suffix": path.suffix.lower(),
        "size_bytes": int(stat.st_size),
    }


def _run_code(
    *,
    code: str,
    workdir: str,
    script_name: str,
    timeout: int,
    language: str,
) -> list[types.TextContent]:
    workdir_path, error = _check_path(workdir, must_exist=False)
    if error:
        return _text(f"ERROR: {error}")
    assert workdir_path is not None

    try:
        workdir_path.mkdir(parents=True, exist_ok=True)
        RUN_LOG_DIR.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        return _text(f"ERROR: unable to create workdir or log dir: {exc}")

    patterns = _DANGEROUS_PYTHON_PATTERNS if language == "python" else _DANGEROUS_R_PATTERNS
    violations = _check_patterns(code, patterns)
    if violations:
        return _text("SECURITY BLOCK:\n" + "\n".join(f"- {item}" for item in violations))

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    suffix = ".py" if language == "python" else ".R"
    script_file = RUN_LOG_DIR / f"{timestamp}_{_sanitize_script_name(script_name, suffix)}"
    try:
        script_file.write_text(code if code.endswith("\n") else code + "\n", encoding="utf-8")
    except OSError as exc:
        return _text(f"ERROR: unable to save managed script copy: {exc}")

    before = _snapshot_dir_state(workdir_path)

    if language == "python":
        env = os.environ.copy()
        env.setdefault("MPLBACKEND", "Agg")
        cmd = [PYTHON_BIN, str(script_file)]
    else:
        if not RSCRIPT_BIN:
            return _text("ERROR: Rscript not found. Set BIOINFO_MCP_RSCRIPT or install R.")
        env = os.environ.copy()
        cmd = [RSCRIPT_BIN, "--vanilla", str(script_file)]

    try:
        result = subprocess.run(
            cmd,
            cwd=workdir_path,
            capture_output=True,
            text=True,
            timeout=timeout,
            env=env,
        )
    except subprocess.TimeoutExpired:
        return _text(
            "\n".join(
                [
                    f"ERROR: {language} analysis timed out after {timeout}s.",
                    f"workdir: {workdir_path}",
                    f"managed_script: {script_file}",
                ]
            )
        )
    except Exception as exc:
        return _text(f"ERROR: failed to execute {language} analysis: {exc}")

    after = _snapshot_dir_state(workdir_path)
    changed_files = _describe_changed_files(before, after)

    lines = [
        f"status: {'PASS' if result.returncode == 0 else 'FAIL'}",
        f"language: {language}",
        f"runner: {cmd[0]}",
        f"workdir: {workdir_path}",
        f"managed_script: {script_file}",
        f"exit_code: {result.returncode}",
    ]

    if changed_files:
        lines.append("changed_files:")
        lines.extend(f"  {item}" for item in changed_files)
    else:
        lines.append("changed_files: none detected")

    if result.stdout.strip():
        lines.append("stdout:")
        lines.append(_truncate(result.stdout.strip(), MAX_STDOUT_CHARS))
    if result.stderr.strip():
        lines.append("stderr:")
        lines.append(_truncate(result.stderr.strip(), MAX_STDERR_CHARS))

    return _text("\n".join(lines))


@MCP.tool()
def list_capabilities() -> list[types.TextContent]:
    """List the general-purpose bioinformatics MCP tools currently available."""
    lines = [
        "Bioinfo Project MCP",
        f"project_root: {PROJECT_ROOT}",
        f"python_runner: {PYTHON_BIN}",
        f"r_runner: {RSCRIPT_BIN or 'not found'}",
        "allowed_roots:",
    ]
    lines.extend(f"  - {root}" for root in ALLOWED_PATHS)
    lines.extend(
        [
            "tools:",
            "  - list_capabilities",
            "  - environment_healthcheck",
            "  - inspect_path",
            "  - read_text_file",
            "  - inspect_tabular",
            "  - inspect_h5ad",
            "  - count_sequences",
            "  - inspect_module",
            "  - function_signature",
            "  - show_source",
            "  - run_python_analysis",
            "  - run_r_analysis",
            "  - validate_results",
        ]
    )
    return _text("\n".join(lines))


@MCP.tool()
def environment_healthcheck() -> list[types.TextContent]:
    """Return a compact snapshot of Python, R, and key bioinformatics packages."""
    packages = [
        "numpy",
        "pandas",
        "scipy",
        "matplotlib",
        "seaborn",
        "anndata",
        "scanpy",
        "squidpy",
        "lifelines",
        "statsmodels",
        "pysam",
        "biopython",
    ]
    lines = [
        "environment_healthcheck",
        f"python_runner: {PYTHON_BIN}",
        f"python_exists: {Path(PYTHON_BIN).exists()}",
        f"r_runner: {RSCRIPT_BIN or 'not found'}",
        f"project_root: {PROJECT_ROOT}",
        "python_packages:",
    ]
    lines.extend(f"  - {name}: {_python_package_version(name)}" for name in packages)

    if RSCRIPT_BIN:
        try:
            res = subprocess.run(
                [RSCRIPT_BIN, "--vanilla", "-e", "cat(as.character(getRversion()))"],
                capture_output=True,
                text=True,
                timeout=20,
            )
            lines.append(f"r_version: {res.stdout.strip() or 'unknown'}")
        except Exception as exc:
            lines.append(f"r_version: error ({exc})")
    return _text("\n".join(lines))


@MCP.tool()
def inspect_path(path: str, max_entries: int = 50) -> list[types.TextContent]:
    """Inspect a path and return compact metadata for a directory or file."""
    target_path, error = _check_path(path, must_exist=True)
    if error:
        return _text(f"ERROR: {error}")
    assert target_path is not None

    try:
        if target_path.is_dir():
            summary = _summarize_directory(target_path, max_entries=max(1, min(max_entries, 200)))
        else:
            summary = _summarize_regular_file(target_path)
    except Exception as exc:
        return _text(f"ERROR: unable to inspect path: {exc}")

    return _text(json.dumps(summary, indent=2))


@MCP.tool()
def read_text_file(path: str, start_line: int = 1, max_lines: int = 80) -> list[types.TextContent]:
    """Read a text file slice with line numbers for logs, scripts, and reports."""
    file_path, error = _check_path(path, must_exist=True)
    if error:
        return _text(f"ERROR: {error}")
    assert file_path is not None

    if file_path.is_dir():
        return _text(f"ERROR: expected a file, got directory: {file_path}")

    start_line = max(1, start_line)
    max_lines = max(1, min(max_lines, 200))
    try:
        numbered_lines, last_line = _preview_lines(file_path, start_line, max_lines)
    except Exception as exc:
        return _text(f"ERROR: unable to read file: {exc}")

    lines = [
        f"path: {file_path}",
        f"start_line: {start_line}",
        f"end_line: {last_line}",
    ]
    lines.extend(numbered_lines or ["<no content in requested range>"])
    return _text("\n".join(lines))


@MCP.tool()
def inspect_tabular(path: str, sample_rows: int = 5) -> list[types.TextContent]:
    """Inspect a CSV, TSV, TXT, or Parquet file and return a compact structured summary."""
    file_path, error = _check_path(path, must_exist=True)
    if error:
        return _text(f"ERROR: {error}")
    assert file_path is not None

    try:
        frame = _read_tabular(file_path, nrows=5000)
    except Exception as exc:
        return _text(f"ERROR: unable to read tabular file: {exc}")

    try:
        import pandas as pd
    except ImportError:
        pd = None  # type: ignore[assignment]

    missing = {col: int(value) for col, value in frame.isna().sum().items()}
    dtypes = {col: str(dtype) for col, dtype in frame.dtypes.items()}
    summary: dict[str, Any] = {
        "path": str(file_path),
        "sampled_rows": int(frame.shape[0]),
        "n_cols": int(frame.shape[1]),
        "columns": frame.columns.tolist(),
        "dtypes": dtypes,
        "missing_per_col": missing,
        "duplicate_rows_in_sample": int(frame.duplicated().sum()),
        "preview": _json_preview_frame(frame, nrows=max(1, min(sample_rows, 8))),
    }

    if pd is not None:
        object_columns = frame.select_dtypes(include=["object", "string"]).columns.tolist()
        blank_strings = {
            col: int(frame[col].astype("string").str.strip().eq("").sum())
            for col in object_columns
        }
        summary["blank_string_per_col"] = blank_strings

    return _text(json.dumps(summary, indent=2))


@MCP.tool()
def inspect_h5ad(path: str) -> list[types.TextContent]:
    """Inspect an AnnData .h5ad file and return a structured summary without loading it fully into memory."""
    file_path, error = _check_path(path, must_exist=True)
    if error:
        return _text(f"ERROR: {error}")
    assert file_path is not None

    if file_path.suffix.lower() != ".h5ad":
        return _text(f"ERROR: unsupported file type for inspect_h5ad: {file_path}")

    try:
        import anndata as ad
    except ImportError as exc:
        return _text(f"ERROR: anndata not available: {exc}")

    try:
        adata = ad.read_h5ad(file_path, backed="r")
        summary = {
            "path": str(file_path),
            "shape": [int(adata.n_obs), int(adata.n_vars)],
            "obs_columns": list(adata.obs.columns[:50]),
            "var_columns": list(adata.var.columns[:50]),
            "layers": sorted(list(adata.layers.keys())),
            "obsm": sorted(list(adata.obsm.keys())),
            "varm": sorted(list(adata.varm.keys())),
            "uns": sorted(list(adata.uns.keys()))[:50],
            "raw_present": adata.raw is not None,
        }
        file_handle = getattr(adata, "file", None)
        if file_handle is not None:
            try:
                file_handle.close()
            except Exception:
                pass
        return _text(json.dumps(summary, indent=2))
    except Exception as exc:
        return _text(f"ERROR: failed to inspect h5ad: {exc}")


@MCP.tool()
def count_sequences(path: str) -> list[types.TextContent]:
    """Count entries in FASTA or FASTQ files, including .gz files, and report basic format metadata."""
    file_path, error = _check_path(path, must_exist=True)
    if error:
        return _text(f"ERROR: {error}")
    assert file_path is not None

    opener = gzip.open if file_path.suffix.lower() == ".gz" else open
    try:
        with opener(file_path, "rt", encoding="utf-8", errors="replace") as handle:
            first_nonempty = ""
            for line in handle:
                if line.strip():
                    first_nonempty = line.strip()
                    break
        if not first_nonempty:
            return _text(f"path: {file_path}\nstatus: FAIL\nreason: empty file")

        with opener(file_path, "rt", encoding="utf-8", errors="replace") as handle:
            if first_nonempty.startswith(">"):
                count = sum(1 for line in handle if line.startswith(">"))
                format_name = "fasta"
            elif first_nonempty.startswith("@"):
                count = 0
                for idx, _line in enumerate(handle, start=1):
                    if idx % 4 == 1:
                        count += 1
                format_name = "fastq"
            else:
                return _text(f"ERROR: unsupported sequence file format for {file_path}")
    except Exception as exc:
        return _text(f"ERROR: unable to count sequences: {exc}")

    return _text(
        "\n".join(
            [
                f"path: {file_path}",
                f"format: {format_name}",
                f"compressed: {str(file_path.suffix.lower() == '.gz').lower()}",
                f"sequence_count: {count}",
                "status: PASS",
            ]
        )
    )


@MCP.tool()
def inspect_module(module_name: str, max_items: int = 25) -> list[types.TextContent]:
    """Inspect a Python module and list version, classes, functions, and submodules."""
    max_items = max(1, min(max_items, 100))
    try:
        module = importlib.import_module(module_name)
    except Exception as exc:
        return _text(f"ERROR: unable to import module {module_name}: {exc}")

    members = inspect.getmembers(module)
    classes = [name for name, obj in members if inspect.isclass(obj) and obj.__module__.startswith(module.__name__)]
    functions = [name for name, obj in members if inspect.isfunction(obj) and obj.__module__.startswith(module.__name__)]
    submodules = [name for name, obj in members if inspect.ismodule(obj) and getattr(obj, "__name__", "").startswith(module.__name__)]

    summary = {
        "module": module_name,
        "file": getattr(module, "__file__", None),
        "version": _python_package_version(module_name),
        "classes": classes[:max_items],
        "functions": functions[:max_items],
        "submodules": submodules[:max_items],
    }
    return _text(json.dumps(summary, indent=2))


@MCP.tool()
def function_signature(module_name: str, object_name: str) -> list[types.TextContent]:
    """Return the signature and first docstring line for a function, method, or class attribute."""
    try:
        module = importlib.import_module(module_name)
        target = _resolve_dotted_attr(module, object_name)
        signature = str(inspect.signature(target))
        doc = inspect.getdoc(target) or ""
        first_line = doc.splitlines()[0] if doc else ""
    except Exception as exc:
        return _text(f"ERROR: unable to inspect {module_name}.{object_name}: {exc}")

    lines = [
        f"module: {module_name}",
        f"object: {object_name}",
        f"signature: {object_name}{signature}",
    ]
    if first_line:
        lines.append(f"doc: {first_line}")
    return _text("\n".join(lines))


@MCP.tool()
def show_source(module_name: str, object_name: str) -> list[types.TextContent]:
    """Show source code for a Python object when available."""
    try:
        module = importlib.import_module(module_name)
        target = _resolve_dotted_attr(module, object_name)
        source = inspect.getsource(target)
    except Exception as exc:
        return _text(f"ERROR: unable to show source for {module_name}.{object_name}: {exc}")

    return _text(
        "\n".join(
            [
                f"module: {module_name}",
                f"object: {object_name}",
                "source:",
                _truncate(source, 8000),
            ]
        )
    )


@MCP.tool()
def run_python_analysis(
    code: str,
    workdir: str = str(DEFAULT_REPORT_DIR),
    script_name: str = "analysis",
    timeout: int = 600,
) -> list[types.TextContent]:
    """Run Python code in the configured bioinformatics environment with an explicit workdir and managed script copy."""
    return _run_code(code=code, workdir=workdir, script_name=script_name, timeout=timeout, language="python")


@MCP.tool()
def run_r_analysis(
    code: str,
    workdir: str = str(DEFAULT_REPORT_DIR),
    script_name: str = "analysis_r",
    timeout: int = 600,
) -> list[types.TextContent]:
    """Run R code with an explicit workdir and managed script copy."""
    return _run_code(code=code, workdir=workdir, script_name=script_name, timeout=timeout, language="r")


@MCP.tool()
def validate_results(path: str, analysis_type: str = "generic") -> list[types.TextContent]:
    """Validate output files with generic plausibility checks rather than workflow-specific logic."""
    file_path, error = _check_path(path, must_exist=True)
    if error:
        return _text(f"ERROR: {error}")
    assert file_path is not None

    suffix = file_path.suffix.lower()
    if suffix not in {".csv", ".tsv", ".txt", ".parquet"}:
        try:
            size = file_path.stat().st_size
        except OSError as exc:
            return _text(f"ERROR: unable to stat file: {exc}")
        lines = [
            "validate_results",
            f"path: {file_path}",
            f"analysis_type: {analysis_type}",
            f"size_bytes: {size}",
            f"status: {'FAIL' if size == 0 else 'PASS'}",
        ]
        return _text("\n".join(lines))

    try:
        frame = _read_tabular(file_path, nrows=10000)
    except Exception as exc:
        return _text(f"ERROR: unable to read results file: {exc}")

    lines = [
        "validate_results",
        f"path: {file_path}",
        f"analysis_type: {analysis_type}",
        f"sampled_shape: {frame.shape[0]}x{frame.shape[1]}",
    ]

    if frame.empty:
        lines.append("status: FAIL")
        lines.append("reason: file is empty")
        return _text("\n".join(lines))

    null_fraction = float(frame.isna().sum().sum()) / float(frame.shape[0] * frame.shape[1])
    lines.append(f"null_fraction: {null_fraction:.3f}")

    if frame.columns.duplicated().any():
        lines.append("warning: duplicate columns detected")
    if int(frame.duplicated().sum()) > 0:
        lines.append(f"warning: duplicate rows in sample = {int(frame.duplicated().sum())}")

    numeric_columns = [col for col in frame.columns if str(frame[col].dtype) not in {"object", "string", "category", "bool"}]
    lines.append(f"numeric_columns_sampled: {len(numeric_columns)}")
    if numeric_columns:
        preview_cols = numeric_columns[:5]
        lines.append("numeric_ranges:")
        for col in preview_cols:
            try:
                col_min = float(frame[col].min())
                col_max = float(frame[col].max())
                lines.append(f"  - {col}: {col_min:.6g}..{col_max:.6g}")
            except Exception:
                lines.append(f"  - {col}: unable to summarize")

    if null_fraction > 0.5:
        lines.append("status: FAIL")
        lines.append("reason: more than 50% null values in sampled data")
    else:
        lines.append("status: PASS")

    return _text("\n".join(lines))


if __name__ == "__main__":
    transport = os.environ.get("BIOINFO_MCP_TRANSPORT", "stdio").strip().lower()
    if transport == "streamable-http":
        MCP.run(transport="streamable-http")
    else:
        MCP.run(transport="stdio")
