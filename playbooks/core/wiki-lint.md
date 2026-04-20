# Wiki Lint Playbook

## Goal
Health-check the wiki as a maintained knowledge base.

## Minimal steps
1. Read `wiki/index.md` and recent entries in `wiki/log.md`.
2. Look for orphan pages, stale claims, missing cross-links, and unresolved contradictions.
3. Update affected pages.
4. Append a `lint` entry to `wiki/log.md`.

## Mandatory checks
- pages linked in `wiki/index.md` still exist
- major concepts have at least one inbound or outbound link
- recent source notes are reflected in relevant overview pages
- reusable findings from recent queries are either filed or explicitly discarded
