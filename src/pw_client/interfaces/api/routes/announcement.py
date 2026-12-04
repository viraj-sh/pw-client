from fastapi import APIRouter, Depends, Security

from pw_client import App
from pw_client.core.announcement.schemas import Annoucement
from pw_client.interfaces.api.deps import get_app, get_session_token

router = APIRouter()


@router.get("/{batch_id}", response_model=list[Annoucement])
async def announcement(
    batch_id: str,
    token: str = Security(get_session_token),
    app: App = Depends(get_app),
    page: int = 1,
) -> list[Annoucement]:
    """Retrieve announcements for a specific batch with pagination."""
    return await app.announcement.announcement(
        token=token, batch_id=batch_id, page=page
    )
