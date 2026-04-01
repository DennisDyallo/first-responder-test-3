# Technical Decisions: get_initials() Bug Fix

## ADR-001: Fix IndexError with list comprehension over hard-coded indexing

**Status:** Accepted

**Context:**
`get_initials()` crashes with `IndexError` on single-word names because the implementation unconditionally accesses `parts[0][0]` and `parts[1][0]`. Any user with a mononym (e.g., "Madonna") causes a 500-level failure.

**Decision:**
Replace the two-part hard-coded index access with a list comprehension:

```python
def get_initials(full_name: str) -> str:
    parts = full_name.split()
    if not parts:
        return ""
    return "".join(p[0].upper() for p in parts)
```

**Rationale:**
- Handles 0, 1, 2, and N-part names uniformly with a single code path.
- No branching per count — the guard clause handles only the empty case.
- Uppercase is applied per-character at extraction time, not post-join.
- Matches the documented expected behavior for all test cases.

**Trade-offs:**
- Marginally less explicit than named index access, but significantly more correct and maintainable.
- A separate branch for single-word names (e.g., `if len(parts) == 1: return parts[0][0].upper()`) was considered but rejected — it duplicates logic and adds a branch that adds no value.

**Alternatives rejected:**

| Alternative | Reason rejected |
|-------------|----------------|
| `try/except IndexError` | Masks bugs; treats symptoms not root cause |
| `parts[0][0] + (parts[1][0] if len(parts) > 1 else "")` | Only fixes the two-word case; breaks for three+ words |
| Separate single-word branch | Adds unnecessary branching; list comprehension covers all cases |

---

## ADR-002: No infrastructure changes for this fix

**Status:** Accepted

**Context:**
The deployment target is Yubico infra-deploykit. The deploykit.yaml already exists with correct structure.

**Decision:**
Make no changes to `deploykit.yaml` or `.github/workflows/deploy.yaml`.

**Rationale:**
The fix is pure in-process string logic. It introduces:
- No external HTTP calls → no new `egressFQDNs`
- No persistent state → no database (`infrastructure.database`)
- No file storage → no bucket (`infrastructure.bucket`)
- No credentials → no secrets
- No new services → no additional components

The existing deployment configuration is complete as-is.

---

## ADR-003: No new dependencies

**Status:** Accepted

**Context:**
Python's standard library provides everything needed: `str.split()`, list comprehensions, `str.upper()`, `str.join()`.

**Decision:**
Add no third-party dependencies.

**Rationale:**
Introducing a library (e.g., a nameparser package) for a one-line fix would add supply-chain risk, maintenance burden, and deployment complexity for zero benefit. The fix is three lines of idiomatic Python.

**Alternatives rejected:**

| Alternative | Reason rejected |
|-------------|----------------|
| `nameparser` library | Overkill; handles cultural name parsing complexity irrelevant here |
| `regex` library | Standard `str.split()` is sufficient for whitespace tokenization |

---

## ADR-004: Empty string guard before comprehension

**Status:** Accepted

**Context:**
`str.split()` on an empty string or whitespace-only string returns `[]`. A list comprehension over an empty list returns `[]`, and `"".join([])` returns `""` — so the guard is technically redundant for correctness. However, it is retained for explicitness.

**Decision:**
Keep the `if not parts: return ""` guard.

**Rationale:**
- Makes the empty-input contract explicit and readable.
- Avoids relying on readers knowing that `"".join([])` is `""`.
- Cost is one branch; benefit is clarity at a boundary condition.

**Trade-off:**
The guard adds one line. The alternative — removing it and relying on `join` of an empty list — is equally correct but less self-documenting.
