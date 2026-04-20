# Bioinfo Project MCP

This project uses a repo-local MCP server designed to stay generalist within bioinformatics.

## Goals
- expose only bioinformatics tools that add value beyond standard OpenCode file access and bash
- keep path rules aligned with this repository
- prefer reproducible repository scripts over opaque in-memory workflows
- stay general-purpose enough to support many workflows without adding one tool per pipeline

## Included tools
- `list_capabilities`
- `environment_healthcheck`
- `inspect_path`
- `read_text_file`
- `inspect_tabular`
- `inspect_h5ad`
- `count_sequences`
- `inspect_module`
- `function_signature`
- `show_source`
- `run_python_analysis`
- `run_r_analysis`
- `validate_results`

## Explicit non-goals
- general file editing
- package installation
- workflow-specific tools for one package or one analysis only
- RAM-only script management as the main workflow

## Source of truth
Repository code in `scripts/`, `wiki/`, `playbooks/`, and `cases/` remains authoritative.
Managed MCP script copies in `logs/mcp_runs/` are execution traces, not maintained assets.
