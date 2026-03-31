# Sprint 1: Fix get_initials() for Single Names

## Sprint Goal
Fix `get_initials()` to handle any number of space-separated name parts and return the correct uppercase initials without crashing.

## Tasks

- [x] Fix core logic and add test coverage
  - [x] coder: Update `get_initials()` in `initials.py` to split on whitespace and map the first character of each part to uppercase, joining them into a single string; return `""` for empty input. Write pytest tests covering: single name, two-part name, three-part name, empty string, and hyphenated name treated as one part.
  - [x] _reviewer: Verify all five test cases pass, the function no longer crashes on single names, and output is always uppercase.

- [x] ❌Confirm deployment manifest and generate README
  - [x] coder: Read `deploykit.yaml` and confirm no changes are needed (no new egress, secrets, database, or bucket). Write `README.md` documenting what the app does, how to run locally, and that the deployment manifest is correct as-is.
  - [x] _reviewer: Validate `deploykit.yaml` is unchanged, `README.md` is present and accurate, and `GET /health` returns HTTP 200.

## Definition of Done

- `get_initials("Madonna")` returns `"M"` without raising an exception
- `get_initials("John Doe")` returns `"JD"`
- `get_initials("John Michael Doe")` returns `"JMD"`
- `get_initials("Mary-Jane Watson")` returns `"MW"`
- `get_initials("")` returns `""`
- All pytest tests pass with zero failures
- `deploykit.yaml` is unchanged from its committed state
- `README.md` exists and documents local setup and deployment
