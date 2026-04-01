# Technical Decisions: get_initials Fix

## ADR-001: Fix get_initials to Handle Variable Word Counts

**Status:** Accepted  
**Date:** 2026-04-02

### Context

`get_initials(full_name)` assumed exactly two name parts (first + last). This caused:
- `IndexError` crash on single-word names (e.g. `"Madonna"`)
- Silent truncation for three-or-more-word names (e.g. `"John Michael Doe"` → `"JD"` instead of `"JMD"`)

### Decision

Replace the fixed two-part assumption with a general list comprehension over all whitespace-split parts:

```python
def get_initials(full_name: str) -> str:
    parts = full_name.split()
    return "".join(part[0].upper() for part in parts)
```

Empty/whitespace-only input returns `""` naturally because `"".split()` yields `[]`.

### Rationale

- `str.split()` without arguments splits on any whitespace and strips leading/trailing whitespace, handling edge cases (multiple spaces, tabs) for free.
- A list comprehension over all parts generalises to any number of words with no branching.
- Zero external dependencies; pure stdlib is sufficient.

### Trade-offs

| Pro | Con |
|-----|-----|
| Handles 1, 2, 3+ words uniformly | No special handling for particles (e.g. "van", "de") — treated as initials like any other word |
| Naturally handles empty/whitespace input | Does not validate that input is a real name |
| No branching — easy to read and test | |

### Alternatives Rejected

**A. Index-based slice `[0]` + `[-1]`**  
Returns only first and last initial, silently drops middle names. Rejected: still wrong for three-word names.

**B. Explicit length checks with if/elif branches**  
Handles known cases (1, 2, 3 words) but fails for 4+ and adds unnecessary complexity. Rejected: the general list comprehension covers all cases with less code.

**C. Regex-based extraction**  
`re.findall(r'\b\w', full_name)` extracts word-boundary characters. Works, but adds a dependency on `re` and is less readable than `split()`. Rejected: no benefit over plain `split()` for this use case.

---

## ADR-002: Scope Limited to initials.py — No Service Layer Changes

**Status:** Accepted  
**Date:** 2026-04-02

### Context

The bug is entirely within the `get_initials` pure function. The deployment target (Yubico infra-deploykit) requires a containerised HTTP service on port 8080 with `GET /health → 200`, but neither the service layer nor the deployment manifest needs modification for this fix.

### Decision

- Modify only `initials.py` and `test_initials.py`.
- Do not modify `deploykit.yaml` or `.github/workflows/deploy.yaml`.

### Rationale

The fix requires no new egress FQDNs, no database, no object storage, and no secrets. The deploykit manifest is already correct. Touching it would risk introducing drift between the declared infrastructure and what the code actually needs.

### Trade-offs

| Pro | Con |
|-----|-----|
| Minimal blast radius — only the broken file changes | If future callers add network calls, the manifest will need updating separately |
| Deployment pipeline unchanged | |

---

## ADR-003: pytest as Test Runner — No Change

**Status:** Accepted  
**Date:** 2026-04-02

### Context

`test_initials.py` already uses pytest. Three test cases cover the fixed scenarios: two-word, three-word, and single-word names.

### Decision

Retain pytest. Add or correct test cases in the existing `test_initials.py` file rather than introducing a second test file.

### Rationale

pytest is already a project dependency. A single test file per module is idiomatic; splitting tests across files for a one-function module adds navigation overhead with no benefit.

### Test Cases Required

| Input | Expected Output | Scenario |
|-------|----------------|----------|
| `"John Doe"` | `"JD"` | Two-word name (regression) |
| `"John Michael Doe"` | `"JMD"` | Three-word name (previously silently broken) |
| `"Madonna"` | `"M"` | Single-word name (previously crashed) |
| `""` | `""` | Empty string (edge case) |
| `"  "` | `""` | Whitespace-only (edge case) |
