# Git Workflow

This project uses Git both for code history and for durable knowledge changes.

## 1. Branch model

Use `main` as the stable branch.

Create short-lived branches for focused work:
- `feat/<short-name>` for new features
- `fix/<short-name>` for bug fixes
- `docs/<short-name>` for documentation only
- `wiki/<short-name>` for durable wiki refactors
- `spike/<short-name>` for experiments

Examples:
- `feat/specialist-routing`
- `fix/mcp-path-check`
- `docs/italian-guide`
- `wiki/core-index-refresh`

## 2. Commit style

Use short, imperative commit messages.

Preferred format:

```text
<type>: <summary>
```

Recommended types:
- `feat`
- `fix`
- `docs`
- `refactor`
- `test`
- `chore`
- `wiki`

Examples:
- `feat: add stats specialist agent`
- `fix: tighten MCP path validation`
- `docs: add step-by-step usage guide`
- `wiki: file reusable dataset analysis notes`
- `chore: bootstrap analytical agent workspace`

## 3. What belongs in one commit

Keep one commit focused on one coherent change.

Good:
- one MCP improvement
- one new specialist
- one documentation pass
- one wiki ingest batch for a single source

Bad:
- model config changes plus unrelated wiki cleanup plus prompt rewrites in one commit

## 4. When to commit

Commit when one of these is true:
- a feature works end to end
- a bug is fixed and verified
- a documentation block is coherent and reviewable
- a wiki update is durable and not provisional

Do not commit:
- half-finished experiments unless you explicitly want a `spike/` branch snapshot
- generated outputs in `reports/`
- transient logs or caches

## 5. Code vs wiki commits

Prefer separating technical and knowledge changes when possible.

Examples:
- code change in one commit
- wiki explanation of that change in a second commit

This makes history easier to read.

## 6. Suggested workflow

1. start from `main`
2. create a short-lived branch
3. make one focused change
4. review with `git diff`
5. commit with a clear message
6. merge or fast-forward back to `main`

## 7. Useful commands

Create a branch:

```bash
git switch -c feat/my-change
```

Check work:

```bash
git status
git diff
git diff --cached
```

Commit:

```bash
git add <files>
git commit -m "feat: add my change"
```

Return to main:

```bash
git switch main
```

## 8. Special rule for this repository

This repository mixes:
- code
- prompts
- wiki knowledge
- playbooks
- case notes

So the best discipline is:
- code commits should stay technically focused
- wiki commits should reflect durable knowledge only
- case notes should be committed only when they are worth keeping as project memory
