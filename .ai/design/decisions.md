# Technical Decisions — get_initials() Bug Fix

## ADR-001: Generalise split-and-map over fixed index access

**Status:** Accepted

**Context:** The original `get_initials()` unconditionally accessed `parts[1]`, assuming at least two space-separated tokens. This causes an `IndexError` for any single-word input.

**Decision:** Replace fixed index access with a list comprehension over all parts: `"".join(p[0].upper() for p in name.split())`. This handles zero, one, or many parts uniformly without branching on length.

**Rationale:** A single expression is less code, fewer conditional paths to test, and scales to three-or-more-part names (e.g. "John Michael Doe" → "JMD") without further changes.

**Trade-offs:**
- Slight behaviour change for names with leading/trailing whitespace — `str.split()` (no argument) strips and collapses internal whitespace, which is correct for names.
- Three-part names now return three initials; prior code would have returned two. This is the intended generalisation per the design spec.

**Alternatives rejected:**
- `if len(parts) == 1: return parts[0][0]` — adds a branch, doesn't generalise to N parts, more code for no gain.
- Catching `IndexError` — masks the bug rather than fixing it; still wrong for three-part names.

---

## ADR-002: Space-only delimiter; hyphens are not separators

**Status:** Accepted

**Context:** Names like "Mary-Jane Watson" could be split on hyphens, yielding "MJW", or treated as one token, yielding "MW".

**Decision:** Use `str.split()` (whitespace only). Hyphens are not separators.

**Rationale:** No product requirement exists to treat hyphens as name-part boundaries. Splitting on hyphens would silently change behaviour for compound surnames (e.g. "Johansson-Lindqvist") in ways callers may not expect. The conservative default is whitespace-only, matching how names are conventionally split for initials.

**Trade-offs:** "Mary-Jane" yields "M", not "MJ". Callers with compound first-name requirements must pre-process input.

**Alternatives rejected:**
- `re.split(r'[\s-]+', name)` — over-generalises; breaks hyphenated surnames.

---

## ADR-003: Empty string input returns empty string (no exception)

**Status:** Accepted

**Context:** `get_initials("")` previously would return `""` or crash depending on implementation. The contract is not defined in legacy code.

**Decision:** Return `""` for empty or whitespace-only input. `"".join(...)` over an empty list is `""` — no special case needed.

**Rationale:** Crashing on empty input pushes error handling to every call site. Returning `""` is a safe, composable default. Call sites that require a non-empty result can validate the return value.

**Trade-offs:** Silent empty return may mask upstream data quality issues. Acceptable given the narrow, utility scope of this function.

**Alternatives rejected:**
- Raise `ValueError` on empty input — forces all callers to wrap in try/except; disproportionate for a string utility.

---

## ADR-004: No HTTP service or infrastructure changes required

**Status:** Accepted

**Context:** Yubico infra-deploykit requires a manifest (`deploykit.yaml`) and a health endpoint. The existing manifest and deploy workflow are already present and correct.

**Decision:** Do not modify `deploykit.yaml` or `.github/workflows/deploy.yaml`. No new egress FQDNs, secrets, database, or bucket are needed — the fix is pure in-process string logic.

**Rationale:** The function has no external I/O. Adding infrastructure complexity would violate YAGNI and introduce unnecessary operational surface.

**Trade-offs:** None — there is no scenario where the bug fix requires external resources.

---

## ADR-005: pytest as the sole test runner; no test doubles needed

**Status:** Accepted

**Context:** Pure string function with deterministic output. No I/O, no side effects.

**Decision:** Use plain `pytest` with direct function calls. No mocks, stubs, or fixtures required.

**Rationale:** Mocking a pure function adds complexity with zero benefit. Each test is `assert get_initials(input) == expected` — maximally readable and maintainable.

**Trade-offs:** None applicable at this scope.
