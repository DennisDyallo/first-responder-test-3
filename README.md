# initials

Extracts initials from a full name string.

## What it does

`get_initials(full_name)` splits a name on whitespace and returns one uppercase initial per part.

| Input | Output |
|-------|--------|
| `"John Doe"` | `"JD"` |
| `"John Michael Doe"` | `"JMD"` |
| `"Madonna"` | `"M"` |
| `""` | `""` |
| `"Mary-Jane Watson"` | `"MW"` |

Hyphenated names are treated as a single part (space-only splitting).

## Run locally

```bash
python initials.py
```

Run tests:

```bash
pytest test_initials.py
```

Requires Python 3 and pytest (`pip install pytest`). No other dependencies.

## Deployment

Deployed via deploykit. The manifest (`deploykit.yaml`) requires no changes — no new egress, secrets, database, or bucket. The app serves a health check at `GET /health` on port 8080.
