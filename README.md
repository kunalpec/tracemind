# TraceMind

TraceMind is an observability platform for monitoring application health,
detecting anomalies, and investigating incidents. The repository currently
contains a small FastAPI backend starter.

## Requirements

- Python 3.14
- [uv](https://docs.astral.sh/uv/)

## Run the API

From the repository root:

```powershell
cd backend
uv sync
uv run uvicorn main:app --reload
```

The API is available at `http://127.0.0.1:8000`. Interactive API documentation
is available at `/docs`, and the health endpoint is `/health`.

## Development

Run the configured linter from the `backend` directory:

```powershell
uv run ruff check .
```

Run the test suite when tests are added:

```powershell
uv run pytest
```
