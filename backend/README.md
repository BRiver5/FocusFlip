# FocusFlip Backend (FastAPI)

Anonymous gameplay-stats API for the FocusFlip memory game. No auth, no passwords —
clients identify themselves with a randomly generated anonymous device ID (UUID v4)
sent as the `X-Device-Id` header and in the request body.

## Requirements

- Python 3.11+

## Setup & run

```bash
cd backend
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate

pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The SQLite database file (`focusflip.db`) is created automatically on first run.
Swap to Postgres later without code changes by setting:

```bash
export DATABASE_URL="postgresql+psycopg://user:pass@host:5432/focusflip"
```

## Endpoints

- `GET  /api/v1/health` — liveness check.
- `POST /api/v1/sessions` — record one completed game.
- `GET  /api/v1/sessions/{device_id}` — paginated session history.
- `GET  /api/v1/stats/{device_id}` — aggregated stats for the Stats screen.

Interactive docs at `http://localhost:8000/docs`.

## CORS

By default all origins are allowed (`CORS_ALLOW_ORIGINS=*`). Restrict in production:

```bash
export CORS_ALLOW_ORIGINS="https://yourdomain.com,https://app.yourdomain.com"
```
