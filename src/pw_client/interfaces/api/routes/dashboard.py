from typing import Literal, Optional

from fastapi import APIRouter, Depends, Security

from pw_client.core.api import App
from pw_client.core.dashboard import BatchStats, QuizStats, SubStats
from pw_client.interfaces.api.deps import get_app, get_session_token

router = APIRouter()


@router.get(
    "/{batch_id}", response_model=Optional[BatchStats | list[SubStats] | list[QuizStats]]
)
async def dashboard(
    batch_id: str,
    type: Literal["batch", "sub", "quiz"] = "batch",
    token: str = Security(get_session_token),
    app: App = Depends(get_app),
) -> Optional[BatchStats | list[SubStats] | list[QuizStats]]:
    """Retrieve dashboard statistics for a batch, its subjects, or quizzes based on the requested type."""
    if type == "sub":
        return await app.dashboard.sub_stats(token=token, batch_id=batch_id)
    elif type == "quiz":
        return await app.dashboard.quiz_stats(token=token, batch_id=batch_id)
    else:
        return await app.dashboard.batch_stats(token=token, batch_id=batch_id)
