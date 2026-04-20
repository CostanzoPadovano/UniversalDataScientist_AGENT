# Wiki Ingest Source Playbook

## Goal
Turn one raw source into durable wiki updates.

## Inputs required
- exact source path in `raw/inbox/` or `raw/sources/`
- source type
- why the source matters for the project

## Minimal steps
1. Read the source directly.
2. Create or update a source summary in `wiki/sources/`.
3. Update affected concept, workflow, tool, or troubleshooting pages.
4. Update `wiki/index.md`.
5. Append an entry to `wiki/log.md`.

## Mandatory checks
- raw source path is exact and stable
- new claims are attributed to the source summary
- contradictions with existing pages are surfaced explicitly
- the source summary names all touched pages

## Allowed outcomes
- new source note plus several page updates
- source note only, if the source adds little new information
- decision to defer integration because the source is low quality or incomplete
