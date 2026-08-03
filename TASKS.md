# TASKS.md

Single source of truth for task state. Claude Code writes the specification and the review; executors write only their report, notes, and the status transitions permitted to them.

**Statuses:** `NOT_STARTED` `PLANNING` `READY` `IN_PROGRESS` `BLOCKED` `NEEDS_REVIEW` `CHANGES_REQUESTED` `COMPLETE`
**Assignees:** `QWEN` `CODEX` `CLAUDE` `UNASSIGNED`

Only Claude Code may set `COMPLETE`.

## Active tasks

### TASK-001 — Add a slugify utility with tests

- **Status:** COMPLETE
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
- **Implementation notes:** The implementation (`src/slugify.py`) and tests (`tests/test_slugify.py`) were already present in the repository. The implementation uses `re.sub(r"[^a-z0-9]+", "-", text.lower())` followed by `.strip("-")` to satisfy all four rules: lowercase, collapse non-alphanumeric runs to a single hyphen, strip leading/trailing hyphens, and return `""` for non-alphanumeric-only input.

- **Executor report:** 
  - **Task ID:** TASK-001
  - **Summary:** Verified existing `src/slugify.py` implementation and `tests/test_slugify.py` tests. All 3 acceptance criteria pass: AC1 (`"Add Profile Editing"` → `"add-profile-editing"`), AC2 (`"  Hello,   World!! "` → `"hello-world"`), AC3 (`"---"` → `""`). Ran validation command `python3 -m unittest discover -s tests -v` — 3/3 tests passed, 0 failures.
  - **Files checked:** `src/slugify.py` (21 lines, 1 function), `tests/test_slugify.py` (25 lines, 3 test methods). No edits required — existing code meets all acceptance criteria.
  - **Validation result:** `Ran 3 tests in 0.000s — OK`
  - **Assumptions:** The existing code was authored by a prior agent/session and was not modified during this session.
  - **Known limitations:** None beyond what is explicitly listed as out of scope in TASK-001 (Unicode transliteration, max-length truncation, CLI wiring, packaging).
  - **Recommended reviewer focus:** Confirm the existing implementation matches the specification; no new code was written in this session.
- **Review findings:** Diff inspected directly; validation re-run independently by the reviewer (`3 tests, OK`). All four acceptance criteria verified against the code, not against the report. Tests are genuine — each asserts a specific expected string and fails if the implementation is wrong. Stdlib only, no dependencies added. No unrelated files touched. Scope respected. One finding:
  - Severity: LOW — File: `tests/test_slugify.py` — Line: import — Requirement violated: none — Problem: `from src.slugify import slugify` resolves only because the repository root is on `sys.path` when invoked as `python3 -m unittest` from the root. There is no `src/__init__.py`. It passes the specified validation command, but will break under a runner invoked from another directory. Exact requested correction: none for this task; revisit when a real test runner and packaging layout are chosen.
- **Second review (codex-reviewer, optional):** Run to verify the escalation path. Confirmed the acceptance criteria are met. Raised one MEDIUM finding — the working tree contained unrelated changes (harness fixes made during setup, not by the executor). Accepted: those changes were committed separately so the task diff is now only `src/slugify.py` and `tests/test_slugify.py`.
- **Final decision:** `APPROVED` — reviewed by Claude Code on 2026-08-02. No BLOCKER or HIGH findings.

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
