"""
System health-check endpoint.

Used by CI/CD smoke tests and uptime monitoring (DoD: Availability).
"""

from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health")
def health_check():
    """Simple liveness probe — returns 200 if the API process is running."""
    return {"status": "ok", "service": "nyx-bms-api"}
