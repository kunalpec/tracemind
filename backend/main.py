from typing import Literal

from fastapi import FastAPI, status
from pydantic import BaseModel

app = FastAPI(
    title="TraceMind API",
    description=(
        "An application observability platform for monitoring health, "
        "detecting anomalies, and investigating incidents."
    ),
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
)


class RootResponse(BaseModel):
    message: str
    version: str


class HealthResponse(BaseModel):
    project: str
    status: Literal["running"]
    version: str


@app.get(
    "/",
    response_model=RootResponse,
    status_code=status.HTTP_200_OK,
    tags=["General"],
    summary="API information",
)
def root() -> RootResponse:
    """Return basic information about the TraceMind API."""

    return RootResponse(
        message="Welcome to TraceMind API",
        version=app.version,
    )


@app.get(
    "/health",
    response_model=HealthResponse,
    status_code=status.HTTP_200_OK,
    tags=["Health"],
    summary="Check application health",
)
def health_check() -> HealthResponse:
    """Check whether the TraceMind API is running."""

    return HealthResponse(
        project="TraceMind",
        status="running",
        version=app.version,
    )
