# TASKS.md

Single source of truth for task state. Claude Code writes the specification and the review; executors write only their report, notes, and the status transitions permitted to them.

**Statuses:** `NOT_STARTED` `PLANNING` `READY` `IN_PROGRESS` `BLOCKED` `NEEDS_REVIEW` `CHANGES_REQUESTED` `COMPLETE`
**Assignees:** `QWEN` `CODEX` `CLAUDE` `UNASSIGNED`

Only Claude Code may set `COMPLETE`.

## Active tasks

### TASK-001 — Add a slugify utility with tests

- **Status:** READY
- **Assigned model:** QWEN
- **Objective:** Provide a `slugify(text)` helper that converts a feature title into the `ai/<feature-slug>` branch suffix used by this workflow.
- **Background:** End-to-end verification of the orchestration setup. Deliberately small and harmless.
- **Architecture decision:** Standalone module with no dependencies, at repository root under `src/`. Python 3, matching the system interpreter. No package scaffolding — this is the first file.
- **Dependencies:** none
- **Relevant existing patterns:** none yet; this establishes the pattern.
- **Likely affected files:** `src/slugify.py`, `tests/test_slugify.py`
- **Implementation requirements:**
  - Lowercase the input.
  - Replace any run of non-alphanumeric characters with a single hyphen.
  - Strip leading and trailing hyphens.
  - Return `""` for input that contains no alphanumeric characters.
- **Acceptance criteria:**
  1. `slugify("Add Profile Editing")` returns `"add-profile-editing"`.
  2. `slugify("  Hello,   World!! ")` returns `"hello-world"`.
  3. `slugify("---")` returns `""`.
  4. Tests cover all three cases.
- **Required tests:** `tests/test_slugify.py`, one assertion per acceptance criterion.
- **Validation commands:** `python3 -m unittest discover -s tests -v`
- **Out of scope:** Unicode transliteration, max-length truncation, CLI wiring, packaging.
- **Implementation notes:** _(executor)_
- **Executor report:** _(executor)_
- **Review findings:** _(Claude Code)_
- **Final decision:** _(Claude Code)_

---

## Task template

Copy this block for each new task.

```markdown
### TASK-NNN — <title>

- **Status:** NOT_STARTED
- **Assigned model:** UNASSIGNED
- **Objective:** <the one outcome this task delivers>
- **Background:** <why, and what the user actually asked for>
- **Architecture decision:** <the decision and the alternatives rejected; link an ADR if one exists>
- **Dependencies:** <other task IDs, libraries, migrations>
- **Relevant existing patterns:** <files to imitate>
- **Likely affected files:** <paths>
- **Implementation requirements:** <bounded, specific, no invention required>
- **Acceptance criteria:** <numbered, each independently checkable>
- **Required tests:** <what must be tested>
- **Validation commands:** <exact, copy-pasteable>
- **Out of scope:** <explicit>
- **Implementation notes:** _(executor)_
- **Executor report:** _(executor)_
- **Review findings:** _(Claude Code)_
- **Final decision:** _(Claude Code — APPROVED | CHANGES_REQUESTED | BLOCKED)_
```
