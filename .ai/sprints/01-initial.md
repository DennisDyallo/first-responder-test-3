# Sprint 01: Fix get_initials for Any Name Length

## Sprint Goal

Fix `get_initials()` to handle single names, two-part names, and 3+ part names by iterating over all whitespace-separated tokens instead of hardcoding two-index access.

## Tasks

- [x] Fix get_initials to handle arbitrary name lengths
  - [x] python-coder: Replace hardcoded `parts[0][0] + parts[1][0]` in `initials.py` with a comprehension that iterates all tokens, uppercases each initial, and joins without delimiter. Handle empty/whitespace input by returning `""`. Run `test_initials.py` to confirm all 3 tests pass.
  - [x] _reviewer: Run `pytest test_initials.py -v` and verify all 3 tests pass (single name, two names, three names). Confirm no IndexError on single-name input. Confirm output is always uppercase with no delimiter.

## Definition of Done

- [x] `get_initials("Madonna")` returns `"M"` (no IndexError)
- [x] `get_initials("John Doe")` returns `"JD"`
- [x] `get_initials("John Michael Doe")` returns `"JMD"`
- [x] `get_initials("")` returns `""` (empty input handled)
- [x] All 3 tests in `test_initials.py` pass with `pytest`
- [x] No other files modified beyond `initials.py`
