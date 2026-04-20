# GEMINI.md - Project Context & Instructions

## Project Overview
**Bio Colleague Vault** is a hybrid bioinformatics workspace and knowledge vault (Obsidian-compatible). It is designed to function as a local analytical assistant for bioinformatics and data science tasks. The project uses a multi-agent system (Orchestrator, Planner, Executor, Reviewer, Wiki-Updater) to process raw data, maintain a knowledge base (wiki), and execute reproducible genomic analyses.

### Key Technologies
- **Languages:** Python (pandas, anndata, scanpy), R (DESeq2), Bash.
- **Bioinfo Tools:** bedtools (v2.31.1), LOUCY/Supreme2 (external).
- **LLM Stack:** Optimized for **local-first** inference via OpenCode.
  - **Preferred:** `Qwen-3.6-35B-A3B-Thinking` (local `llama.cpp` or `Ollama`).
  - **Bridge:** OpenCode for multi-agent routing and tool call execution.
- **MCP:** Custom Python-based Bioinformatics MCP server for environment health checks and managed code execution.
- **Interface:** Obsidian (for vault browsing) and Gemini CLI/OpenCode (for execution).

---

## Directory Structure
- `raw/`: Immutable source layer. Contains original papers, articles, and data metadata.
  - `raw/inbox/`: Landing zone for new materials.
  - `raw/sources/`: Curated source files.
- `wiki/`: The "Compiled Knowledge Layer."
  - `wiki/core/`: General data analysis and statistical knowledge.
  - `wiki/domains/bioinfo/`: Bioinformatics-specific knowledge and conventions.
  - `wiki/sources/`: One summary note per ingested raw source.
  - `wiki/queries/`: Reusable answers and complex query results.
- `scripts/`: Reproducible analysis code (Python, R, Shell).
- `data/`: Local input data (e.g., ChIP-seq files). *Not committed to Git.*
- `reports/`: Generated outputs, classification results, and final Excel reports.
- `logs/`: Execution traces and MCP-managed script copies.
- `playbooks/`: Reusable operational checklists (Core and Domain-specific).
- `prompts/`: System prompts for the agentic orchestration system.
- `mcp/`: Source code for the custom `bioinfo` Model Context Protocol server.

---

## Development & Operations

### Operating Modes
- **General Mode:** Default. Focuses on tabular data QC, statistical profiling, and general analysis.
- **Bioinfo Mode:** Activated for omics, sequencing, and genomic interval tasks. Uses domain-specific playbooks (e.g., ChIP-seq SE analysis).

### Core Workflows
1. **Ingest:** Move raw material to `raw/sources/` -> Create wiki source note -> Update `wiki/index.md` and `wiki/log.md`.
2. **Analysis:** Identify target samples -> Convert to BED (if genomic) -> Intersect/Classify -> Generate Report -> Verify.
3. **Knowledge Persistence:** Store reusable logic in `scripts/` and findings in `wiki/queries/` or `cases/`.

### Key Commands
- **Environment Check:** Use MCP tool `environment_healthcheck`.
- **Model Control:** Local launcher scripts or equivalent startup commands can handle model routing and server startup.

---

## Conventions & Rules
- **Non-negotiable:** Never claim completion without code execution. Always inspect output files before interpreting.
- **Data Integrity:** Derive unique IDs for genomic regions using `CHROM:START-STOP` format (original `REGION_ID` may be non-unique).
- **Reproducibility:** Prefer repository scripts in `scripts/` over one-off shell commands.
- **Git:** Use `main` for stable; use `feat/`, `fix/`, `wiki/` prefixes for branches. Do not commit large data or generated reports.
- **Validation:** Every analysis must be verified by the `reviewer` agent before final delivery.

---

## Specialist Agents Registry
- `data-qc-senior`: Schema review and data readiness.
- `stats-senior`: Statistical framing and inference limits.
- `bioinfo-senior`: Omics, sequencing, and genomic interval workflows.
