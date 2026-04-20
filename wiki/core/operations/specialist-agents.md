# Specialist Agents

## Purpose
Define optional specialist advisors that can be called by the orchestrator or explicitly by the user.

## Core principle
The system defaults to the generalist core. Specialist agents are invoked only when:
- the user explicitly asks for one
- the task clearly crosses into a specialist domain
- the orchestrator needs a focused advisory review before execution or interpretation

## Available specialists
- `data-qc-senior`
  Use for schema review, leakage risk, duplicate units, split design, and analytical readiness.
- `stats-senior`
  Use for statistical framing, model choice, assumptions, multiplicity, and inference limits.
- `bioinfo-senior`
  Use for omics, sequencing, AnnData, genomic intervals, DE workflows, and biomedical survival contexts.

## Invocation rules
- Specialists advise; they do not replace the executor.
- The orchestrator may call more than one specialist if their scopes are genuinely distinct.
- If the task is adequately handled by the general core, do not call a specialist.
- If a specialist is called, summarize its advice in the final plan or review.

## Model routing note
- When running on local `llama.cpp`, prefer `qwen3.6-35b-a3b-thinking` for orchestrator and review agents only if the server is launched with `--no-prefill-assistant`.
- The project validated this path on `2026-04-20` with a forced `executor` then `reviewer` handoff that returned cleanly to the orchestrator.
- Keep `qwen3.5-27b-fast` as the fallback route if the `35B` server is unavailable or handoff behavior regresses.
- Use the matching launcher so it also syncs `opencode.json` to the same profile before OpenCode is opened.

## How to add a new specialist
1. Create a new file in `.opencode/agents/`.
2. Give it a narrow scope and advisory-only permissions by default.
3. Add its name to `opencode.json` task permissions.
4. Update this page and the orchestrator prompt with its activation criteria.
