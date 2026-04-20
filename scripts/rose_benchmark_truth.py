#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path


CUTOFF_RE = re.compile(r"#Using cutoff of ([0-9.]+) for Super-Stitched Peaks")


def count_data_rows(path: Path, skip_header_lines: int) -> int:
    with path.open("r", encoding="utf-8") as handle:
        for _ in range(skip_header_lines):
            next(handle)
        return sum(1 for _ in handle)


def parse_cutoff(path: Path) -> float:
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            match = CUTOFF_RE.search(line)
            if match:
                return float(match.group(1))
    raise ValueError(f"Could not find cutoff in {path}")


def count_unique_genes(path: Path) -> int:
    genes: set[str] = set()
    with path.open("r", encoding="utf-8") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        for row in reader:
            gene = row["GENE_NAME"].strip()
            if gene:
                genes.add(gene)
    return len(genes)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate a ROSE benchmark ground-truth summary from SuperStitched outputs."
    )
    parser.add_argument("input_dir", type=Path)
    parser.add_argument("output_tsv", type=Path)
    args = parser.parse_args()

    rows = []
    for sample_dir in sorted(p for p in args.input_dir.iterdir() if p.is_dir()):
        sample_name = sample_dir.name
        super_table = next(sample_dir.glob("*_SuperStitched.table.txt"))
        genes_table = next(sample_dir.glob("*_SuperStitched.table_withGENES.txt"))

        parts = sample_name.split("_")
        sample_code = parts[0]
        sample_label = parts[-1]
        genome_label = parts[-2]

        rows.append(
            {
                "sample_dir": sample_name,
                "sample_code": sample_code,
                "sample_label": sample_label,
                "genome_label": genome_label,
                "super_cutoff": f"{parse_cutoff(super_table):.4f}",
                "super_rows": str(count_data_rows(super_table, skip_header_lines=6)),
                "unique_genes": str(count_unique_genes(genes_table)),
            }
        )

    args.output_tsv.parent.mkdir(parents=True, exist_ok=True)
    with args.output_tsv.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "sample_dir",
                "sample_code",
                "sample_label",
                "genome_label",
                "super_cutoff",
                "super_rows",
                "unique_genes",
            ],
            delimiter="\t",
        )
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
