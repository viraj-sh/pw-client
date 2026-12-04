from fastapi import APIRouter, Depends, Security

from pw_client.core.api import App
from pw_client.core.quiz import QuizDetail, QuizResult
from pw_client.interfaces.api.deps import get_app, get_session_token
from pw_client.interfaces.api.schema import QuizRequest

router = APIRouter()


@router.post("", response_model=list[QuizDetail])
async def quiz_details(
    body: QuizRequest,
    token: str = Security(get_session_token),
    app: App = Depends(get_app),
) -> list[QuizDetail]:
    """Retrieve the details and questions of a specific quiz."""
    return await app.quiz.quiz_details(token=token, quiz_id=body.quiz_id)


@router.get("/{test_mapping_id}/result", response_model=QuizResult)
async def quiz_result(
    test_mapping_id: str,
    token: str = Security(get_session_token),
    app: App = Depends(get_app),
) -> QuizResult:
    """Retrieve the result and performance details of a completed quiz."""
    return await app.quiz.quiz_result(test_mapping_id=test_mapping_id, token=token)
