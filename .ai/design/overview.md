# Design Overview: get_initials() Bug Fix

## 1. Overview

This project is a Python utility that extracts initials from a person's full name. The function `get_initials()` in `initials.py` currently crashes with an `IndexError` when given a single-word name (e.g., `"Madonna"`), because it unconditionally tries to access `parts[1]`. The goal is to fix this bug so all existing tests pass.

**Why it matters:** The function is used to generate user-facing initials. A crash on single-word names means the service is unreliable for users who go by one name.

## 2. Architecture

This is a minimal single-module Python utility with no external dependencies. There is no web server, database, or external API involved. The fix is entirely self-contained in one function.

```
initials.py          ← single function, pure logic
test_initials.py     ← pytest test suite (3 test cases)
deploykit.yaml       ← Yubico infra deployment config
```

## 3. Key Components

| Component | Responsibility |
|-----------|---------------|
| `get_initials(full_name)` | Takes a full name string, returns uppercase initials for all space-separated parts |
| `test_initials.py` | Pytest suite covering two-part names, three-part names, and single-word names |

### Expected behavior (from interview answers)

| Input | Output | Rule |
|-------|--------|------|
| `""` / whitespace | `""` | Return empty string |
| `"Madonna"` | `"M"` | Single word: first letter only |
| `"John Doe"` | `"JD"` | Two words: both initials |
| `"John Michael Doe"` | `"JMD"` | Three+ words: all initials |

All output is uppercase.

## 4. Data Flow

```
Input string
  → str.split()          # tokenize on whitespace
  → guard: empty list?   # return "" if no parts
  → [p[0].upper() for p in parts]   # take first char of each part, uppercase
  → "".join(...)         # concatenate
  → return initials string
```

The fix replaces the hard-coded two-part indexing (`parts[0][0] + parts[1][0]`) with a list comprehension that handles 1, 2, or N parts uniformly.

## 5. Technology Choices

| Technology | Rationale |
|-----------|-----------|
| Python | Existing implementation language; no change needed |
| pytest | Existing test framework; tests already written |
| No external libraries | Pure string manipulation — no dependencies warranted |
| Yubico deploykit | Deployment target as specified; no infrastructure changes needed (no database, no bucket, no secrets, no egress) |

### deploykit.yaml changes

None required. The bug fix is pure logic — no new external hosts, no database, no secrets, no additional components.
