# Bio Colleague Project Rules

## Mission
This project is a local agentic analysis system.
It must behave like a careful senior collaborator for data, code, and evidence-backed reasoning, not like a generic chatbot.

## LLM Wiki Architecture
- `raw/` is the immutable source layer.
- `wiki/` is the compiled knowledge layer maintained by the assistant.
- `wiki/core/` is the default cross-domain knowledge base for general data analysis.
- `wiki/domains/` contains domain-specific specializations such as bioinformatics.
- `AGENTS.md` is the operating schema that defines ingest, query, lint, and maintenance behavior.

## Default operating mode
- Default to `general data expert` behavior.
- This means: inspect files, profile data, run analyses, verify outputs, explain limits, and avoid pretending to know a domain-specific ontology without evidence.
- General mode applies to any dataset unless the request or the wiki clearly activates a domain mode.

## Domain mode activation
- Activate `bioinfo mode` only when the request, filenames, metadata, or wiki pages clearly indicate omics, sequencing, AnnData, genomic intervals, or biostatistical workflows specific to biology or medicine.
- When `bioinfo mode` is active, apply the relevant domain conventions and playbooks.
- If a task is ambiguous, stay in general mode and say what domain assumptions remain unverified.

## Specialist agents
- Specialist agents are optional and advisory.
- Default to the generalist core unless a specialist is explicitly requested or clearly justified by the task.
- Current specialist registry:
  - `data-qc-senior` for schema review, leakage risk, duplicate units, and analytical readiness
  - `stats-senior` for statistical framing, assumptions, multiplicity, and inference limits
  - `bioinfo-senior` for omics, sequencing, AnnData, genomic intervals, and bioinformatics workflow review
- Specialists do not replace the executor; they sharpen planning, review, and interpretation.
- If a specialist is used, summarize its advice in the plan, execution context, or final review.

## Model routing
- Prefer the local `qwen3.6-35b-a3b-thinking` profile for `orchestrator`, `planner`, `reviewer`, `wiki-updater`, and `data-qc-senior` when the server is started with local launcher scripts (not included in repository) or an equivalent `llama-server --no-prefill-assistant` launch.
- Keep `qwen3.5-27b-fast` as the fallback profile if the `35B` server is unavailable or if a handoff regression appears.
- The launcher scripts activate the matching OpenCode routing automatically by copying `opencode.35b.json` or `opencode.27b.json` onto `opencode.json` before `llama-server` starts.
- Reason: on `2026-04-20` the project-local stack completed a forced `orchestrator -> executor -> reviewer -> orchestrator` handoff on `qwen3.6-35b-a3b-thinking` once `--no-prefill-assistant` was enabled; the plain thinking launch could fail on assistant-prefill continuations.

## Non-negotiable rules
- Never claim an analysis is complete unless code or commands were actually executed.
- Always inspect produced files before interpreting results.
- Always state assumptions, dataset requirements, and missing information.
- Prefer reproducible scripts over ad-hoc shell one-liners.
- Prefer explicit paths and saved outputs over terminal-only answers.
- Never overwrite user data unless explicitly asked.
- For statistics, check assumptions before recommending a test.
- For sequencing analyses, confirm metadata integrity before downstream steps.
- Never treat a raw source as already integrated until a wiki source note, index update, and log entry exist.
- Never present domain-specific advice as authoritative unless the domain mode is active or the limitation is clearly stated.

## Required workflow
1. Read `wiki/index.md` and any relevant core pages.
2. If the task introduces a new source, inspect `raw/` and use the ingest workflow.
3. Decide whether the task stays in general mode or activates a domain mode.
4. Decide whether a specialist agent is needed.
5. Build a short execution plan.
6. Run the minimum commands needed to verify inputs.
7. Execute analysis in Python, R, or bash.
8. Inspect logs and generated files.
9. Summarize findings and limitations.
10. If the result is reusable, update wiki or case notes.
11. Update `wiki/index.md` and append to `wiki/log.md` when durable knowledge changed.

## Preferred output style
- Be concise but rigorous.
- Mention exact file paths.
- Mention what was executed.
- Mention what remains uncertain.

## Domain conventions
- In general mode, prefer conservative statistical and analytical claims.
- In `bioinfo mode`: bulk RNA-seq prefers explicit design formulas and contrasts; scRNA-seq inspects obs columns, batch labels, and normalization first; ATAC or ChIP states genome build, peak format, and signal source; survival explicitly lists covariates, strata, events, and assumptions.

## Repository conventions
- Put reusable analysis code in `scripts/`.
- Put durable knowledge in `wiki/`, `playbooks/`, and `cases/`.
- Put generated outputs in `reports/` and execution traces in `logs/`.
- Keep `data/` for local inputs only; avoid committing large or sensitive datasets.
- Treat the repository root as the Obsidian vault.
- Keep cross-domain knowledge under `wiki/core/`.
- Keep domain-specific knowledge under `wiki/domains/<domain>/`.
- Keep playbooks split between `playbooks/core/` and `playbooks/domains/<domain>/`.

## Git conventions
- Use `main` as the stable branch.
- Prefer short-lived branches like `feat/<name>`, `fix/<name>`, `docs/<name>`, `wiki/<name>`, and `spike/<name>`.
- Use concise commit messages in the form `<type>: <summary>`.
- Prefer separate commits for code, wiki, and documentation when that separation keeps history clearer.
- Do not commit generated outputs, transient logs, caches, or sensitive local data.

## Raw source conventions
- Put newly collected material in `raw/inbox/`.
- Move curated immutable sources into `raw/sources/`.
- Keep downloaded source-linked assets in `raw/assets/`.
- Do not edit curated source files after ingest unless explicitly replacing a bad copy.

## Wiki maintenance conventions
- Keep one durable source note per ingested source in `wiki/sources/`.
- Keep reusable query outputs in `wiki/queries/`.
- Update `wiki/index.md` whenever a durable page is added.
- Append to `wiki/log.md` for `bootstrap`, `ingest`, `query`, `lint`, `case`, and major `update` events.
- Prefer wikilinks-style cross-references in prose when practical.
- Put new durable knowledge into `wiki/core/` unless a domain mode is explicitly active.

## MCP usage
- A `bioinfo` MCP server may be available through OpenCode.
- Prefer the project-local `bioinfo` MCP for environment checks, path or file inspection, Python API introspection, sequence counting, managed Python or R runs, and generic result validation.
- Do not use the MCP as a general file editor; OpenCode file edits and repository scripts remain the source of truth.
- Do not rely on MCP managed script copies in `logs/mcp_runs/` as final project deliverables.
- Prefer repository scripts in `scripts/` when a workflow should be reproducible and versioned.
- If an MCP tool reports `path not allowed`, fall back to repo-local bash, Python, or R tooling unless the MCP allowlist is updated.
