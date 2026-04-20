# Wiki Log

This file is append-only and chronological.

## Conventions
- Each entry starts with `## [YYYY-MM-DD] action | title`
- Actions should be one of `bootstrap`, `ingest`, `query`, `lint`, `case`, or `update`
- Mention exact pages touched and source paths when relevant

## [2026-04-19] bootstrap | Initial vault scaffold
- Created `raw/`, `wiki/log.md`, source and query templates, and operational playbooks
- Prepared the repository to be used as an Obsidian vault and llm-wiki workspace

## [2026-04-19] update | Generalist core plus bioinfo mode
- Refactored the schema so default behavior is general data analysis rather than bioinformatics-first
- Added `wiki/core/` and `playbooks/core/` for cross-domain workflows
- Added `wiki/domains/bioinfo/index.md` and `playbooks/domains/bioinfo/` to keep bioinformatics as an explicit specialization

## [2026-04-19] update | Specialist advisory agents
- Added `data-qc-senior`, `stats-senior`, and `bioinfo-senior` as optional specialist subagents
- Updated the orchestrator schema so specialists are called only when explicitly requested or clearly justified

## [2026-04-19] update | Git workflow conventions
- Added a repository Git workflow guide with branch naming and commit conventions
- Documented Git rules in the project schema and linked the guide from the main README

## [2026-04-19] update | Multi-agent model routing
- Routed `orchestrator`, `planner`, `reviewer`, `wiki-updater`, and `data-qc-senior` to the existing `qwen3.5-27b-fast` local profile
- Kept the local `qwen3.6-35b-a3b-thinking` profile available for direct single-agent work and heavier specialist analysis
- Documented the local `llama.cpp` thinking-mode handoff limitation in `AGENTS.md`, `README.md`, and `wiki/core/operations/specialist-agents.md`

## [2026-04-20] update | 35B thinking multi-agent handoff validated
- Added `scripts/start_qwen3.6_35b-a3b_thinking_no_prefill.bat` as the preferred local `llama.cpp` launcher for `Qwen3.6-35B-A3B`
- Updated `opencode.json` so `orchestrator`, `planner`, `reviewer`, `wiki-updater`, and `data-qc-senior` route to `llama_local/qwen3.6-35b-a3b-thinking`
- Validated a forced `orchestrator -> executor -> reviewer -> orchestrator` run against `reports/opencode_smoke.csv` without the earlier assistant-prefill handoff failure
- Repositioned `qwen3.5-27b-fast` as the fallback route and updated `AGENTS.md`, `README.md`, and `wiki/core/operations/specialist-agents.md`
- Tightened `prompts/orchestrator.txt` to avoid redundant executor loops and to finalize immediately after a reviewer `PASS` or `FAIL`

## [2026-04-20] update | OpenCode fallback model endpoint restored
- Added `qwen3.5-27b-fast` to `opencode.json` via a dedicated local provider that points to `http://127.0.0.1:8033/v1`
- Set `small_model` to `llama_local_fast/qwen3.5-27b-fast` while keeping `llama_local/qwen3.6-35b-a3b-thinking` as the primary route
- Aligned the OpenCode config with `scripts/start_qwen3.5_27b_fast_opencode.bat`

## [2026-04-20] update | Launcher-driven OpenCode profile sync
- Added `opencode.35b.json` and `opencode.27b.json` as explicit routing profiles for the local OpenCode setup
- Updated the `35B` and `27B` launcher scripts to copy the matching profile onto `opencode.json` before starting `llama-server`
- Preserved `35B no-prefill` as the default active profile while making the `27B` fallback route automatic for `orchestrator`, `planner`, `reviewer`, `wiki-updater`, and `data-qc-senior`
