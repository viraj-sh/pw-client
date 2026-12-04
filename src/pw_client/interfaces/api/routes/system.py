from fastapi import APIRouter, Depends, Response

from pw_client import __version__
from pw_client.core.api import App
from pw_client.interfaces.api.deps import get_app

router = APIRouter()


@router.get("/health")
async def health(app: App = Depends(get_app)) -> dict[str, bool]:
    """Report the health of the application's shared clients"""
    return await app.health()


@router.get("/ready")
async def ready(response: Response, app: App = Depends(get_app)) -> dict[str, bool]:
    """Readiness check. Returns 503 if any shared client is not healthy"""
    checks = await app.health()
    if not all(checks.values()):
        response.status_code = 503
    return checks


@router.get("/version")
async def version() -> dict[str, str]:
    """Report the installed package version."""
    return {"version": __version__}
