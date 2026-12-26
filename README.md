# TraceMind

## Development

Requirements: Python 3.14, [uv](https://docs.astral.sh/uv/), and Docker.

From the repository root, start the database:

```powershell
Copy-Item backend/.env.example backend/.env # first time only
docker compose --env-file backend/.env -f backend/docker-compose.db.yml up -d
```

Start the API:

```powershell
cd backend
uv sync
uv run uvicorn app.main:app --reload
```

API docs: `http://127.0.0.1:8000/docs`
