# Agent Invocation Log

## Metadata

| Field | Value |
|-------|-------|
| Timestamp | 2026-04-02T00:41:59+02:00 |
| Sprint | 1 |
| Phase | implement |
| Task | 0 - Rewrite `get_initials` in `initials.py` to split on whitespace, handle empty/whitespace input by returning `""`, return a single uppercase character for single-word input, and join all first characters uppercased for multi-word input; ensure all existing pytest cases in `test_initials.py` pass |
| Agent | claude |
| Skill | coder |
| Duration | 35.30s |
| Status | success |

## Prompt

```
You are working on a software project.

## Design Context

# Design Overview: get_initials Fix

## 1. Overview

`initials.py` exposes a single utility function, `get_initials(full_name)`, that converts a full name string into its initials. The current implementation assumes exactly two name parts (first + last), causing an `IndexError` crash for single-word names and silently dropping the middle initial for three-or-more-word names.

**Goal:** Fix `get_initials` so that:
- Single-word input (e.g. `"Madonna"`) returns a single uppercase character (`"M"`).
- Multi-word input (e.g. `"John Michael Doe"`) returns all initials (`"JMD"`).
- Empty or whitespace-only input returns `""`.
- Output is always uppercase.

## 2. Architecture

This is a single-file Python utility with no external dependencies and no service layer. The fix is entirely self-contained within `initials.py`.

```
initials.py          ← pure function, no I/O
test_initials.py     ← pytest test suite (3 cases)
```

The project is deployed as a containerised service on Yubico infra-deploykit. The container exposes port 8080 and must respond `200` on `GET /health`. No database, bucket, secrets, or external egress is required.

## 3. Key Components

| Component | File | Responsibility |
|-----------|------|----------------|
| Initials utility | `initials.py` | `get_initials(full_name) -> str` — splits on whitespace, extracts first character of each part, joins uppercase |
| Test suite | `test_initials.py` | Pytest cases: two-name, three-name, single-name |
| Deployment manifest | `deploykit.yaml` | Declares app name, team, port 8080, health check path, egress whitelist |
| CI/CD pipeline | `.github/workflows/deploy.yaml` | Builds and deploys to Yubico infra-deploykit on push |

## 4. Data Flow

```
caller passes full_name (str)
        │
        ▼
split on whitespace → parts: list[str]
        │
        ├─ len == 0  → return ""
        │
        └─ len >= 1  → [part[0].upper() for part in parts]
                                │
                                ▼
                        join → return initials string
```

No network calls, no file I/O, no side effects.

## 5. Technology Choices

| Choice | Rationale |
|--------|-----------|
| Python | Existing language of the codebase; no change needed |
| pytest | Already used in `test_initials.py`; standard Python test runner |
| No external libraries | Pure stdlib — `str.split()` and a list comprehension are sufficient |
| deploykit.yaml unchanged | No new egress, database, bucket, or secrets required by this fix |


## Skill Guidelines


# Coder

Write clean, maintainable code and tests together.

## Principles
- Keep functions small and focused
- Use meaningful names
- Handle errors appropriately
- Follow language conventions

## Testing
- Write tests alongside your implementation — do NOT leave testing for a separate step
- Test happy path, error conditions, and edge cases
- Keep dependencies minimal

**IMPORTANT**: This skill is for implementation only. Do NOT modify sprint
checkboxes or mark tasks as complete. Only the reviewer skill can do that.


## Current Task

**Main Task**: Fix get_initials implementation and verify all tests pass

**Sub-task**: Rewrite `get_initials` in `initials.py` to split on whitespace, handle empty/whitespace input by returning `""`, return a single uppercase character for single-word input, and join all first characters uppercased for multi-word input; ensure all existing pytest cases in `test_initials.py` pass

## Instructions

Complete the sub-task above. Output any files that should be created or modified.
For each file, use this format:

### File: path/to/file.ext
```
file contents here
```

If no files need to be created, just describe what you did.
```

## Response

```
All 3 tests pass. The fix replaces the hardcoded `parts[0][0] + parts[1][0]` with a join over all parts, with an empty-input guard:

```python
def get_initials(full_name):
    """Return the initials of a full name."""
    parts = full_name.split()
    if not parts:
        return ""
    return "".join(part[0].upper() for part in parts)
```
```

