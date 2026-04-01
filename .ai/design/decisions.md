# Technical Decisions: get_initials Utility

## ADR-001: Fix get_initials to Handle Single-Word Names

**Status:** Accepted  
**Date:** 2026-04-01

### Context

`get_initials(full_name)` crashes with `IndexError` when given a single-word name (e.g. `"Madonna"`). The original implementation hard-codes `parts[0][0] + parts[1][0]`, assuming at least two name parts always exist. Tests covering single-word input fail.

### Decision

Replace the fixed two-part concatenation with an iteration over all parts:

```python
def get_initials(full_name: str) -> str:
    parts = full_name.split()
    return "".join(part[0].upper() for part in parts if part)
```

### Rationale

- Handles any name length ≥ 1 without special-casing
- No new dependencies — stdlib `str.split()` and a generator expression
- Consistent output: all initials are uppercased regardless of input casing
- Defensive `if part` guard handles accidental double-spaces in input

### Trade-offs

| Concern | Decision |
|---------|----------|
| Empty string input | Returns `""` — callers are responsible for validating non-empty input before calling |
| Punctuation in names (e.g. `O'Brien`) | First character of each space-delimited token is taken; `O'Brien` → `O`, which is correct |
| All-whitespace input | `split()` returns `[]`; `"".join([])` returns `""` — safe, no crash |

### Alternatives Rejected

**Guard with `if len(parts) >= 2`:** Would silently return only the first initial for single-word names while claiming to return initials. Inconsistent behavior is worse than a crash because it is harder to detect.

**Regex-based extraction:** Over-engineered for a whitespace-split problem. Adds cognitive overhead with no correctness benefit for the stated input domain.

**Raising a `ValueError` for single-word names:** Considered, but the design specifies single-word names are valid input (e.g. mononyms). Crashing is wrong; returning `"M"` for `"Madonna"` is correct.

---

## ADR-002: No New Infrastructure for This Fix

**Status:** Accepted  
**Date:** 2026-04-01

### Context

The fix is a pure string-manipulation change in `initials.py`. The deployment target is Yubico infra-deploykit, where `deploykit.yaml` is already scaffolded.

### Decision

Do not modify `deploykit.yaml` or `.github/workflows/deploy.yaml`. No new egress FQDNs, database, object storage, or secrets are required.

### Rationale

- The function is stateless and has no external calls
- All writable state (if any) lives in `/tmp` per platform constraint, but this function has no writable state at all
- The existing health check (`GET /health → 200`) is unaffected by the logic change

### Alternatives Rejected

**Adding a caching layer:** No repeated computation here; a name-to-initials lookup is microseconds. Caching would add infrastructure complexity with zero user-visible benefit.

**Storing results in Postgres:** The function is pure — same input always produces same output. A database would be pure overhead.

---

## ADR-003: Test-First Verification of the Fix

**Status:** Accepted  
**Date:** 2026-04-01

### Context

The bug was caught by a failing test. The fix must be verified by making that test pass without breaking existing passing tests.

### Decision

The test suite in `test_initials.py` is the authoritative correctness gate. The fix is complete when:

1. Single-word name test passes (`"Madonna"` → `"M"`)
2. Two-word name test passes (`"John Doe"` → `"JD"`)
3. Three-word name test passes (`"John Michael Doe"` → `"JMD"`)
4. No new test failures introduced

### Rationale

pytest is already the test runner. Adding test cases for the boundary condition (single word) before writing the fix would be the purest TDD approach, but since the failing test already exists, the cycle is: run → observe failure → fix → run → observe pass.

### Alternatives Rejected

**Manual testing only:** No reproducible record of correctness. Any future refactor could re-introduce the bug silently.

**Type-checking with mypy as the sole gate:** Static analysis cannot verify runtime behavior for an `IndexError` triggered by runtime input length.
