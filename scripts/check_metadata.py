#!/usr/bin/env python3

import csv
import json
import sys
from pathlib import Path

import pandas as pd


def infer_separator(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix == ".csv":
        return ","
    if suffix in {".tsv", ".txt"}:
        return "\t"
    sample = path.read_text(encoding="utf-8", errors="ignore")[:4096]
    try:
        return csv.Sniffer().sniff(sample, delimiters=",\t;").delimiter
    except csv.Error:
        return ","


def find_id_column(columns: list[str]) -> str | None:
    candidates = {
        "sample",
        "sample_id",
        "sampleid",
        "id",
        "barcode",
        "cell",
        "cell_id",
        "patient",
        "patient_id",
        "donor",
        "donor_id",
    }
    lowered = {column.lower(): column for column in columns}
    for candidate in candidates:
        if candidate in lowered:
            return lowered[candidate]
    return None


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: check_metadata.py <metadata.csv|metadata.tsv>", file=sys.stderr)
        return 1

    path = Path(sys.argv[1]).expanduser().resolve()
    if not path.exists():
        print(json.dumps({"error": f"File not found: {path}"}))
        return 2

    separator = infer_separator(path)
    frame = pd.read_csv(path, sep=separator)

    object_columns = frame.select_dtypes(include=["object", "string"]).columns.tolist()
    blank_string_per_col = {
        column: int(frame[column].astype("string").str.strip().eq("").sum())
        for column in object_columns
    }

    summary = {
        "path": str(path),
        "separator": "\\t" if separator == "\t" else separator,
        "n_rows": int(frame.shape[0]),
        "n_cols": int(frame.shape[1]),
        "columns": frame.columns.tolist(),
        "missing_per_col": {column: int(value) for column, value in frame.isna().sum().items()},
        "blank_string_per_col": blank_string_per_col,
        "duplicate_rows": int(frame.duplicated().sum()),
    }

    id_column = find_id_column(frame.columns.tolist())
    if id_column is not None:
        summary["id_column"] = id_column
        summary["duplicate_ids"] = int(frame[id_column].duplicated().sum())
        summary["unique_ids"] = int(frame[id_column].nunique(dropna=True))

    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
