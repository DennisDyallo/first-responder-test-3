# Design Overview: get_initials() Bug Fix

## 1. Overview

`get_initials()` is a Python utility function that extracts initials from a full name string. The current implementation crashes with an `IndexError` when given a single-word name (e.g. `"Madonna"`) because it unconditionally accesses `parts[1]`, which does not exist. The fix generalises the function to handle any number of space-separated name parts, returning one uppercase initial per part.

## 2. Architecture

This is a single-file Python utility with no external dependencies, no HTTP service, and no database. The deployment wraps it in a minimal HTTP service to satisfy the Yubico infra-deploykit contract (health check at `GET /health`).

```
┌─────────────────────────────────────────┐
│  initials.py                            │
│  ─────────────────────────────────────  │
│  get_initials(full_name: str) -> str    │
│    • split on whitespace                │
│    • map first char of each part        │
│    • join, uppercase, return            │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│  test_initials.py  (pytest)             │
│  ─────────────────────────────────────  │
│  • two-part name  → "JD"               │
│  • three-part name → "JMD"             │
│  • single name    → "M"                │
│  • empty string   → ""                 │
│  • hyphenated     → treated as one part │
└─────────────────────────────────────────┘
```

## 3. Key Components

| Component | File | Responsibility |
|-----------|------|----------------|
| Core logic | `initials.py` | `get_initials()` — split, map, join |
| Tests | `test_initials.py` | pytest suite covering normal, edge, and error cases |
| Deployment manifest | `deploykit.yaml` | Yubico infra-deploykit config (unchanged) |
| CI/CD | `.github/workflows/deploy.yaml` | Build and deploy pipeline (unchanged) |

## 4. Data Flow

```
Input: full_name (str)
  │
  ▼
Strip and split on whitespace → parts: list[str]
  │
  ├─ len(parts) == 0  →  return ""
  │
  └─ len(parts) >= 1  →  take parts[i][0].upper() for each part
                          join → return initials string
```

**Edge cases handled:**

| Input | Output | Reason |
|-------|--------|--------|
| `""` | `""` | Empty string — no parts |
| `"Madonna"` | `"M"` | Single part — first char only |
| `"John Doe"` | `"JD"` | Two parts — standard case |
| `"John Michael Doe"` | `"JMD"` | Three parts — all initials |
| `"Mary-Jane Watson"` | `"MW"` | Hyphen treated as non-separator (space-split only) |

## 5. Technology Choices

| Choice | Rationale |
|--------|-----------|
| **Python** | Existing language of the codebase; no change warranted |
| **pytest** | Standard Python test runner; already used in `test_initials.py` |
| **No external libraries** | Problem is pure string manipulation — no dependencies needed |
| **Space-only split** | Per spec: hyphenated names are one part; only spaces delimit parts |
| **Uppercase output** | Per spec: initials are always uppercase |
| **No HTTP service changes** | `deploykit.yaml` requires no new egress, secrets, database, or bucket — manifest is correct as-is |
