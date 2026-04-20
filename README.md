# Universal Data Scientist AGENT

This repository is a local-first analytical workspace template built for OpenCode plus Obsidian.
It defaults to general data analysis and can activate domain-specific behavior such as bioinformatics when the task requires it.

## Local-First Architecture
This agent is built for high-privacy, high-performance analysis using local LLMs.
- **Orchestration:** [OpenCode](https://opencode.ai/) (multi-agent routing & tool execution).
- **Default behavior:** General data expert with optional specialist advisors.
- **Domain behavior:** `bioinfo mode` is available when the task clearly concerns omics, sequencing, AnnData, genomic intervals, or biostatistics.
- **Core Model:** Optimized for `Qwen-3.6-35B-A3B-Thinking` (or equivalent reasoning-capable local models).
- **Inference:** Works with `llama.cpp` or `Ollama` local endpoints.

## Setup & Installation

### 1. Requirements
- **Hardware:** 32GB+ RAM recommended for 35B models.
- **Python:** Python 3.10+ (Conda/Miniforge recommended).
- **R:** Optional (required for DESeq2 or specific bioinfo scripts).
- **Tooling:** `bedtools` (v2.31.1+) must be in your system PATH.

### 2. Environment Setup
```bash
# Install Python dependencies
pip install -r requirements.txt
```

### 3. OpenCode Configuration
1. Copy `opencode.example.json` to `opencode.json`.
2. Edit `opencode.json` to point `baseURL` to your local LLM server (default: `http://127.0.0.1:8036/v1`).
3. Ensure `python` resolves to the interpreter you want OpenCode to use for the repo-local MCP server, or set `BIOINFO_MCP_PYTHON`.

### 4. Open in Obsidian
- Open this repository root as an **Obsidian Vault**.
- The vault acts as the assistant's memory (Wiki layer) and your analysis logs.

## Directory Structure
- `raw/`: Immutable sources (papers, data metadata).
- `wiki/`: Compiled knowledge maintained by the agents.
- `scripts/`: Reproducible analysis code (Python, R, Shell).
- `playbooks/`: Reusable operational checklists for the agents.
- `data/`: Local inputs (Genomic data, TSV, etc. - Ignored by Git).
- `reports/`: Generated results and summary reports (Ignored by Git).
- `logs/`: Execution traces and validation artifacts (Ignored by Git).
- `mcp/`: Custom Bioinformatics MCP server implementation.

## Basic Workflow
1. Drop new material into `raw/inbox/`.
2. Let the orchestrator ingest the source into the `wiki/`.
3. Plan and execute analysis using the `executor` and `reviewer` agents.
4. Store durable findings in `wiki/queries/` or `cases/`.

## Template Notes
- `opencode.json`, `data/`, `reports/`, `logs/`, `.codex/`, and local launcher scripts are intentionally local-only.
- Example bioinformatics scripts under `scripts/` are kept as reproducible examples, but the repository itself is designed to stay general by default.
- Paths in tracked scripts resolve relative to the repository unless you override them with environment variables.

## Documentation
- [Docs index](./docs/README.md)
- [Step-by-Step Guide](./docs/step-by-step-guide.md)
- [Guida Rapida IT](./docs/guida-rapida-it.md)
