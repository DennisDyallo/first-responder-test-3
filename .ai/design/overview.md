# Design Overview: get_initials Utility

## 1. Overview

This project provides a single Python utility function, `get_initials(full_name)`, that extracts the initials from a person's full name. It is deployed as a minimal service on Yubico's infra-deploykit platform. The immediate goal is to fix a crash that occurs when the input contains only a single word (e.g. `"Madonna"`), making the function handle all name lengths correctly.

## 2. Architecture

The project is a single-component Python service with no external dependencies or database. It is self-contained and stateless.

```
┌─────────────────────────────┐
│  initials.py                │
│  ┌───────────────────────┐  │
│  │  get_initials(name)   │  │
│  └───────────────────────┘  │
└─────────────────────────────┘
         ▲
         │  imported by
┌─────────────────────────────┐
│  test_initials.py           │
│  (pytest test suite)        │
└─────────────────────────────┘
```

Deployment adds a thin HTTP wrapper to satisfy the deploykit health check requirement (`GET /health → 200`), but the core logic lives entirely in `initials.py`.

## 3. Key Components

| Component | File | Responsibility |
|-----------|------|----------------|
| Core function | `initials.py` | `get_initials(full_name)` — splits name on whitespace, returns one initial per part joined together |
| Test suite | `test_initials.py` | pytest cases covering two-word, three-word, and single-word names |
| Deployment config | `deploykit.yaml` | Declares app name, team, port (8080), subdomain, and health check path |

## 4. Data Flow

```
Input: full_name (str)
  │
  ▼
split() → list of name parts
  │
  ▼
For each part → take first character (upper)
  │
  ▼
Join all initials → return str

Examples:
  "John Doe"         → ["John", "Doe"]        → "JD"
  "John Michael Doe" → ["John","Michael","Doe"]→ "JMD"
  "Madonna"          → ["Madonna"]             → "M"
```

**Bug:** The original implementation hard-codes `parts[0][0] + parts[1][0]`, which raises an `IndexError` when there is only one part. The fix is to iterate over all parts and join their first characters, making it work for any name length ≥ 1.

## 5. Technology Choices

| Choice | Rationale |
|--------|-----------|
| **Python** | Already in use; no build step required for this utility |
| **pytest** | Standard Python test runner; tests already written against it |
| **No external libraries** | The operation (string split + index) is stdlib-only; adding a dependency would be over-engineering |
| **Yubico deploykit** | Target deployment platform; `deploykit.yaml` already scaffolded — no changes required for this fix (no new egress, no database, no secrets) |
