# Sprint 1: Fix get_initials for single and multi-word names

## Sprint Goal

Fix `get_initials()` to handle single-word names, three-or-more-word names, and empty input correctly so all tests pass.

## Tasks

- [x] Fix get_initials implementation and verify all tests pass
  - [x] coder: Rewrite `get_initials` in `initials.py` to split on whitespace, handle empty/whitespace input by returning `""`, return a single uppercase character for single-word input, and join all first characters uppercased for multi-word input; ensure all existing pytest cases in `test_initials.py` pass
  - [x] _reviewer: Run the full test suite and confirm zero failures, verify output is always uppercase, single-word returns one character with no period, three-word returns three characters, and empty string returns `""`

## Definition of Done

- `get_initials("Madonna")` returns `"M"`
- `get_initials("John Michael Doe")` returns `"JMD"`
- `get_initials("")` returns `""`
- `get_initials("   ")` returns `""`
- All existing tests in `test_initials.py` pass with no modifications to the test file
- Output is always uppercase
- `deploykit.yaml` is unchanged (no new egress, database, bucket, or secrets required)
- `GET /health` returns HTTP 200
