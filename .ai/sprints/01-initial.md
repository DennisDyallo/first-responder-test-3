# Sprint 1: Fix get_initials Single-Word Crash

## Sprint Goal
Fix the `get_initials()` crash on single-word names so all tests pass.

## Tasks

- [x] Fix core logic and verify tests pass
  - [x] coder: Update `get_initials()` in `initials.py` to iterate over all name parts instead of hard-coding `parts[0][0] + parts[1][0]`, ensuring single-word, two-word, and three-word names all return correct initials; confirm existing `test_initials.py` cases pass with `pytest`
  - [x] _reviewer: Run `pytest` and confirm zero failures; verify `get_initials("Madonna")` returns `"M"`, `get_initials("John Doe")` returns `"JD"`, and `get_initials("John Michael Doe")` returns `"JMD"`

- [x] Verify deployment config requires no changes
  - [x] coder: Read `deploykit.yaml` and confirm no new egress FQDNs, database, bucket, or secrets are needed for this fix; leave `deploykit.yaml` and `.github/workflows/deploy.yaml` unchanged
  - [x] _reviewer: Confirm `deploykit.yaml` is unmodified and `GET /health` returns 200 when the service is started

## Definition of Done

- `pytest` exits with 0 failures
- `get_initials()` handles names with one, two, and three or more words without raising an exception
- `deploykit.yaml` and `.github/workflows/deploy.yaml` are unchanged
- No new files created beyond what the fix requires
