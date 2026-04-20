# Step-by-Step Guide

This guide explains how to use the agent as a general analytical system with optional specialist advisors.

## 1. Understand the operating model

The repository is both:
- an OpenCode project
- an Obsidian vault
- a local `llm-wiki` workspace

The default mode is `general data expert`.
Specialists are called only when:
- you ask for one explicitly
- the task clearly requires one

Current specialists:
- `data-qc-senior`
- `stats-senior`
- `bioinfo-senior`

## 2. Start the local model

Run the local `llama.cpp` server with your preferred launcher or startup command.

Launcher scripts are optional and typically remain local-only rather than versioned in the template.

If you keep local launcher scripts, they can also sync the active OpenCode routing profile into:
- `opencode.json`

Open OpenCode after the launcher if you want the selected profile to be picked up immediately.
Treat `opencode.json` as the active profile file, because switching launcher rewrites it.

## 3. Open the vault

Open the repository root as an Obsidian vault.

Use Obsidian to browse:
- `wiki/`
- `raw/`
- `cases/`
- `playbooks/`

Do not use Obsidian as the main execution environment. OpenCode remains the main working interface.

## 4. Open OpenCode on the repository

Start OpenCode in this repository and let it load:
- `AGENTS.md`
- `opencode.json`
- the local MCP server
- the wiki structure

At this point the orchestrator can work in:
- general mode
- `bioinfo mode`
- general mode plus one or more specialist advisors

## 5. Use the right input folder

Use these folders consistently:
- `raw/inbox/` for new material not yet processed
- `raw/sources/` for curated immutable sources
- `raw/assets/` for downloaded source-linked attachments
- `reports/` for generated outputs
- `logs/` for execution traces

For reusable knowledge:
- `wiki/sources/` for per-source notes
- `wiki/queries/` for reusable answers
- `cases/` for real analysis notes

## 6. First test: generic dataset

Start with a non-domain-specific dataset.

Example prompt:

```text
Analyze this dataset in general mode.
Inspect schema and quality first, propose a plan, execute the analysis, save outputs in reports/, and summarize findings with limitations.
Call data-qc-senior only if the dataset structure is unclear.
```

What should happen:
1. the orchestrator reads the core wiki
2. the planner proposes a minimal plan
3. the executor inspects and analyzes the data
4. the reviewer checks the outputs
5. the wiki-updater files durable findings if useful

## 7. Second test: specialist on demand

If you want a specialist, say it directly.

Examples:

```text
Analyze this CSV in general mode, but ask stats-senior to review the test choice before interpretation.
```

```text
Inspect this dataset and use data-qc-senior before any modeling.
```

```text
Use bioinfo-senior for this h5ad workflow.
```

## 8. Use `bioinfo mode` only when appropriate

The system should enter `bioinfo mode` when the task clearly concerns:
- RNA-seq
- single-cell data
- AnnData `.h5ad`
- genomic intervals
- sequencing metadata
- biomedical survival analysis

Example:

```text
This is a bulk RNA-seq task.
Use bioinfo mode.
Check metadata integrity, propose the DE workflow, run the analysis, and review the outputs.
```

## 9. Ingest sources into the wiki

When you add a new paper, note, or notebook:
1. put it in `raw/inbox/`
2. move it to `raw/sources/` once curated
3. ask the agent to ingest it

Example:

```text
Ingest this source into the wiki.
Create a source note, update the relevant pages, update wiki/index.md, and append to wiki/log.md.
```

Use these playbooks as reference:
- [playbooks/core/wiki-ingest-source.md](../playbooks/core/wiki-ingest-source.md)
- [playbooks/core/wiki-file-query.md](../playbooks/core/wiki-file-query.md)
- [playbooks/core/wiki-lint.md](../playbooks/core/wiki-lint.md)

## 10. Ask for reusable outputs

If you want a result to persist, say so explicitly.

Example:

```text
If the answer is reusable, file it into wiki/queries/ and update the index and log.
```

This prevents good work from disappearing into chat history.

## 11. Run periodic maintenance

From time to time, ask for a wiki health check.

Example:

```text
Run a wiki lint pass.
Check for stale pages, missing cross-links, orphan notes, and recent results that should be filed.
```

## 12. Good prompt patterns

Use prompts that specify:
- mode: general or domain-specific
- input paths
- expected outputs
- whether a specialist should be called
- whether the result should be filed into the wiki

Strong example:

```text
Analyze /path/to/data.csv in general mode.
Inspect schema first, use data-qc-senior if row semantics are unclear, run the minimum useful analysis, save outputs in reports/test_run/, and file a reusable query note if the result is worth keeping.
```

Weak example:

```text
Look at this and tell me what you think.
```

## 13. Default mental model

Use the system like this:
- general analyst by default
- specialist when needed
- executor for real work
- reviewer for trust
- wiki for memory

That is the intended operating model.
