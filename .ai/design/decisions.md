# Technical Decisions: get_initials() Bug Fix

## ADR-001: Replace Hardcoded Index Access with Iteration

**Status:** Accepted

**Context:**
`get_initials()` hardcodes `parts[0][0] + parts[1][0]`, assuming every name has exactly two whitespace-separated tokens. This crashes with `IndexError` on single names ("Madonna") and silently drops initials for 3+ part names ("John Michael Doe" returns "JD" instead of "JMD").

**Decision:**
Replace the two-index access with a generator expression over all tokens: `"".join(part[0].upper() for part in parts)`.

**Rationale:**
- Handles 0, 1, 2, or N tokens uniformly with no special-case branches.
- A single expression replaces a multi-line conditional, reducing surface area for bugs.
- Idiomatic Python — `str.split()` + comprehension + `"".join()` is the standard pattern for this class of problem.

**Alternatives rejected:**

| Alternative | Why rejected |
|---|---|
| **If/elif chain** (`if len == 1 ... elif len == 2 ... else`) | Adds branching complexity for a problem that has a uniform solution. Each branch is a separate code path to test and maintain. |
| **Try/except around index access** | Masks the root cause (hardcoded assumption) rather than fixing it. Would still silently drop initials for 3+ names. |
| **Regex-based extraction** (`re.findall(r'\b[a-zA-Z]', name)`) | Over-engineered for the problem. Adds a dependency on `re`, introduces questions about Unicode word boundaries, and is harder to read for no benefit. |

**Trade-offs:**
- The fix treats each whitespace-separated token equally. Hyphenated names like "Mary-Jane" produce one initial ("M"), not two. This is the expected behavior per the test spec and matches common convention.
- No validation is added for non-alphabetic input (e.g., numbers, symbols). The function returns the first character of each token regardless. This is intentional — the function is a simple utility, not an input validation layer.

---

## ADR-002: Use `str.split()` Without Arguments

**Status:** Accepted

**Context:**
The tokenization strategy determines how the function handles whitespace edge cases — leading/trailing spaces, multiple consecutive spaces, tabs, etc.

**Decision:**
Use `str.split()` with no arguments (not `str.split(" ")`).

**Rationale:**
- `str.split()` splits on any whitespace (spaces, tabs, newlines) and collapses consecutive whitespace into a single delimiter.
- Returns an empty list for empty or whitespace-only strings, so `"".join(...)` naturally produces `""` with no special-case code.
- `str.split(" ")` would produce empty strings from consecutive spaces (e.g., `"John  Doe".split(" ")` yields `["John", "", "Doe"]`), which would then crash on `""[0]`.

**Alternatives rejected:**

| Alternative | Why rejected |
|---|---|
| `str.split(" ")` | Breaks on multiple spaces, tabs, or leading/trailing whitespace. Requires additional filtering of empty tokens. |
| `str.strip().split()` | Redundant — `str.split()` already handles leading/trailing whitespace. |

---

## ADR-003: No Additional Test Cases Beyond the Spec

**Status:** Accepted

**Context:**
The test file defines three cases: two names, three names, single name. Additional edge cases (empty string, whitespace-only, Unicode, hyphenated names) could be tested.

**Decision:**
Do not add test cases beyond what `test_initials.py` specifies. The fix is verified by the existing three tests.

**Rationale:**
- The goal is a bug fix, not a feature expansion. The three tests define the contract.
- The comprehension-based implementation inherently handles edge cases (empty input, extra whitespace) without special code, so additional tests would be verifying Python stdlib behavior, not application logic.
- Adding tests beyond scope risks scope creep and implies a maintenance commitment the project may not need.

**Trade-off:**
- If future callers pass unexpected input (empty strings, non-Latin characters), there are no tests documenting the expected behavior. This is acceptable for a single-function utility — the implementation is simple enough to reason about directly.
