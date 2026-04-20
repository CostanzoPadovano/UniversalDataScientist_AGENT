#!/usr/bin/env python3

import json
import re
import sys
from pathlib import Path


IMPORT_PATTERN = re.compile(r"^\s*(?:import\s+[A-Za-z0-9_., ]+|from\s+[A-Za-z0-9_.]+\s+import\s+.+)$")
READ_PATTERNS = [
    re.compile(r"(?:pd|pandas)\.read_[a-z_]+\(\s*['\"]([^'\"]+)['\"]"),
    re.compile(r"(?:sc|scanpy)\.read(?:_[a-z0-9_]+)?\(\s*['\"]([^'\"]+)['\"]"),
    re.compile(r"read_h5ad\(\s*['\"]([^'\"]+)['\"]"),
    re.compile(r"readRDS\(\s*['\"]([^'\"]+)['\"]"),
    re.compile(r"fread\(\s*['\"]([^'\"]+)['\"]"),
    re.compile(r"open\(\s*['\"]([^'\"]+)['\"]"),
]
WRITE_PATTERNS = [
    re.compile(r"\.to_[a-z_]+\(\s*['\"]([^'\"]+)['\"]"),
    re.compile(r"(?:plt\.)?savefig\(\s*['\"]([^'\"]+)['\"]"),
    re.compile(r"write_h5ad\(\s*['\"]([^'\"]+)['\"]"),
    re.compile(r"write(?:\.[a-z_]+)?\(\s*['\"]([^'\"]+)['\"]"),
    re.compile(r"(?:saveRDS|write\\.csv|write\\.table|ggsave)\(\s*['\"]([^'\"]+)['\"]"),
]
PLOT_PATTERNS = [
    re.compile(r"\bplt\.[A-Za-z_]+\("),
    re.compile(r"\bsns\.[A-Za-z_]+\("),
    re.compile(r"\bsc\.pl\.[A-Za-z_]+\("),
    re.compile(r"\bsq\.pl\.[A-Za-z_]+\("),
    re.compile(r"\bggplot\("),
    re.compile(r"\bDimPlot\("),
    re.compile(r"\bFeaturePlot\("),
    re.compile(r"\bVlnPlot\("),
]


def collect_matches(patterns: list[re.Pattern[str]], text: str) -> list[str]:
    matches: list[str] = []
    for pattern in patterns:
        matches.extend(pattern.findall(text))
    return matches


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: summarize_notebook.py <notebook.ipynb>", file=sys.stderr)
        return 1

    path = Path(sys.argv[1]).expanduser().resolve()
    if not path.exists():
        print(json.dumps({"error": f"File not found: {path}"}))
        return 2

    notebook = json.loads(path.read_text(encoding="utf-8"))
    cells = notebook.get("cells", [])
    code_cells = [cell for cell in cells if cell.get("cell_type") == "code"]

    imports: set[str] = set()
    file_reads: set[str] = set()
    outputs_saved: set[str] = set()
    plotting_calls: set[str] = set()

    for cell in code_cells:
        source = "".join(cell.get("source", []))
        for line in source.splitlines():
            if IMPORT_PATTERN.match(line):
                imports.add(line.strip())

        file_reads.update(collect_matches(READ_PATTERNS, source))
        outputs_saved.update(collect_matches(WRITE_PATTERNS, source))

        for pattern in PLOT_PATTERNS:
            plotting_calls.update(match.group(0)[:-1] for match in pattern.finditer(source))

    summary = {
        "path": str(path),
        "n_cells": len(cells),
        "n_code_cells": len(code_cells),
        "imports": sorted(imports),
        "file_reads": sorted(file_reads),
        "outputs_saved": sorted(outputs_saved),
        "plotting_calls": sorted(plotting_calls),
    }

    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
