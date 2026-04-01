# Sprint 1: Fix get_initials() crash on single-word names

## Sprint Goal

Fix the `IndexError` crash in `get_initials()` so the function correctly handles single-word, two-word, three-or-more-word, and empty inputs, and all tests pass.

## Tasks

- [x] Fix get_initials() logic and verify all tests pass
  - [x] coder: Replace the hard-coded two-part indexing in `get_initials()` with a list comprehension that handles 0, 1, 2, or N space-separated parts — returning `""` for empty/whitespace input and uppercase initials for all other cases — then confirm all pytest tests pass with `pytest test_initials.py`
  - [x] _reviewer: Run `pytest test_initials.py` and confirm all tests pass with zero failures; verify edge cases (empty string, single word, two words, three words) produce the correct uppercase output

## Definition of Done

- `get_initials("")` returns `""`
- `get_initials("Madonna")` returns `"M"`
- `get_initials("John Doe")` returns `"JD"`
- `get_initials("John Michael Doe")` returns `"JMD"`
- All existing pytest tests pass with zero failures
- No external dependencies added
- `deploykit.yaml` unchanged (no infrastructure changes required)
