"""
Application entrypoint.

Wires together routers, middleware, and CORS. The zero-trust gateway
middleware (auth/RBAC/rate-limiting/audit logging) will be registered
here in T1-007/T1-008/T1-009.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import health
from app.core.config import get_settings

settings = get_settings()

app = FastAPI(
    title=settings.APP_NAME,
    version="0.1.0",
    openapi_url=f"{settings.API_V1_PREFIX}/openapi.json",
    docs_url=f"{settings.API_V1_PREFIX}/docs",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix=settings.API_V1_PREFIX)


@app.get("/")
def root():
    """Root endpoint — basic service identification."""
    return {"service": settings.APP_NAME, "status": "running"}
