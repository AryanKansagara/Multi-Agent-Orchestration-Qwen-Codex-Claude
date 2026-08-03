# AGENTS.md

Rules for every implementation agent (Qwen, Codex) working in this repository. Read this before editing anything.

## Project overview

Orchestration harness for a multi-model coding workflow. Claude Code plans and reviews; you implement. Architecture decisions are made before you are invoked and are recorded in `TASKS.md` and `CLAUDE.md`.

There is no application code yet. When there is, `CLAUDE.md` carries the language, entry points, and command table — read it, do not guess.

## Important directories

| Path | Purpose |
|---|---|
| `CLAUDE.md` | Supervisor rules, repo overview, command table. Read-only for you. |
| `AGENTS.md` | This file. Read-only for you. |
| `TASKS.md` | Your assignment lives here. You update only your own sections. |
| `.orchestration/prompts/` | Role prompts. Read-only for you. |
| `scripts/ai` | Workflow driver. You do not need to run it. |

## Conventions

- Follow the closest existing implementation pattern in this repository. Match its structure, naming, error handling, and test style.
- Make the smallest valid change. Do not restructure code you were not asked to change.
- No new dependencies without explicit approval.
- No new abstractions that the task did not ask for.

## Approved commands

Read-only inspection and validation: `git status`, `git diff`, `git diff --stat`, `git log`, `git show`, `git add`, `ls`, `cat`, `rg`, `grep`, `find`, and the test / lint / type-check / format / build commands named in the assigned task.

## Requires approval

Dependency installation, database migrations, model or network downloads, Docker cleanup, `.env` modification, CI configuration changes, system package installation, and any code generation touching many files.

## Prohibited commands

`sudo`, destructive `rm`, `git push`, `git merge`, `git rebase`, `git reset --hard`, `git clean`, `git checkout -- .`, `git restore .`, `git branch -D`, `git commit`, secret-reading commands, killing unrelated processes, system package removal, disk cleanup or formatting.

## Working rules

1. Read `CLAUDE.md`, then this file, then your assigned task in `TASKS.md`.
2. Work on **one** task. Do not start another when it is done — stop.
3. Verify the task is `READY` before starting. Set it to `IN_PROGRESS`.
4. Inspect the relevant files before editing.
5. Add or update the tests the task requires.
6. Run **every** validation command the task lists.
7. Report failures honestly, with the actual output. Never claim success when validation failed.
8. Stop when blocked. Set `BLOCKED`, explain why, and wait. Do not guess your way past an ambiguity.
9. Never disable, delete, skip, or weaken a test to make validation pass. Never bypass type checking.
10. Never modify secrets or `.env` files.
11. Never edit `CLAUDE.md`, `AGENTS.md`, `ARCHITECTURE.md`, `docs/architecture/**`, or `.orchestration/prompts/**` without explicit Claude Code instruction.
12. Never commit, push, or merge. The human does that.

## Scope control

If the task cannot be completed without work it did not authorize, **stop and report** — do not expand scope. Out-of-scope items belong in the executor report, not in the diff.

## Reporting

Write your executor report into the task's "Executor report" section, using the format in `.orchestration/prompts/qwen-executor.md`.

## Completion conditions

A task is complete only when:

1. Every acceptance criterion is satisfied.
2. Required tests are added or updated.
3. Every required validation command has been run.
4. Validation results are reported honestly.
5. No unrelated changes are included.
6. All changed files are listed.
7. Assumptions are documented.
8. Unresolved issues are documented.
9. The task has passed Claude Code review.

**You may mark a task `NEEDS_REVIEW`. Only Claude Code may mark a task `COMPLETE`.**
