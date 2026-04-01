# Agent Invocation Log

## Metadata

| Field | Value |
|-------|-------|
| Timestamp | 2026-04-02T00:40:47+02:00 |
| Sprint | 0 |
| Phase | decisions |
| Task | 2 - Generate technical decisions |
| Agent | claude |
| Skill | _planner |
| Duration | 45.37s |
| Status | success |

## Prompt

```
You are a software architect. Based on the project goal and design, document key technical decisions.

## Goal

get_initials() crashes or returns wrong result for single-word names. Tests fail.

## Deployment Target: Yubico infra-deploykit

`deploykit.yaml` and `.github/workflows/deploy.yaml` already exist in this repo with correct structure.

**Do NOT** change `name`, `team`, or `subdomain` unless the task explicitly requires it.
**Do NOT** regenerate either file from scratch — only add or modify specific fields.
**Do NOT** modify `.github/workflows/deploy.yaml` — it is correct as-is.

**Read `deploykit.yaml` before writing any code.** After coding, update it ONLY if your code requires:
- Additional `egressFQDNs` entries (external hosts your code calls). Example: add `api.github.com` to the existing list.
- `infrastructure.database: true` + component `sqlProxy: true` (if Postgres needed)
- `infrastructure.bucket: true` (if object storage needed)
- `infrastructure.secrets` entries + component `secrets` references
- Additional `env` key-value pairs
- Additional components (if multiple services)
- Custom `dockerfile` path

### Code constraints (MUST follow while writing code)

| Constraint | Detail |
|-----------|--------|
| Read-only filesystem | Only `/tmp` is writable (RAM-backed, lost on restart) |
| Single HTTP port | One port per component, default 8080 |
| Health check | `GET /health` must return HTTP 200 (required for public subdomain) |
| Secrets as files | Mounted at `/etc/secrets/<name>` — read from files, NOT env vars |
| Egress whitelist | All external hosts must be declared in `egressFQDNs` — undeclared traffic is blocked |
| No config maps | Not supported by deploykit |

### If your app needs a database

- Set `infrastructure.database: true` and `sqlProxy: true` on the component
- Connect via injected environment variables (no hardcoded credentials):
  - `DEPLOYKIT_POSTGRES_HOST` = `127.0.0.1` (via Cloud SQL Auth Proxy)
  - `DEPLOYKIT_POSTGRES_PORT` = `5432`
  - `DEPLOYKIT_POSTGRES_USER` = IAM-based (no password needed)
  - `DEPLOYKIT_POSTGRES_DB` = app name
  - `DEPLOYKIT_POSTGRES_URI` = full connection string

### If your app needs object storage

- Set `infrastructure.bucket: true`
- Bucket is named `yubi-<app-name>`

### Other injected environment variables (available automatically)

- `DEPLOYKIT_APP_NAME` — app name
- `DEPLOYKIT_COMMIT_SHA` — build commit hash
- `DEPLOYKIT_PUBLIC_FQDN` — public hostname (e.g. `<app-name>.yubi.dev`)

## Design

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


## Instructions

Create a technical decisions document (ADR style) covering:
1. Key architectural decisions and their rationale
2. Trade-offs considered
3. Alternatives rejected and why

Keep it focused on the important decisions. Use markdown formatting.

IMPORTANT: Write the complete document content directly to this file path: /Users/Dennis.Dyall/Code/y/first-responder/src/FirstResponder/data/flows/b7bf31ddf43b47a79448a2436d00163b/repo/.ai/design/decisions.md
Do not create any other files. Do not output any summary or commentary. Just write the document to that exact path.
```

## Response

```

```

