import httpx

from pw_client.core.clients.http import HTTPClient
from pw_client.core.constants import build_headers
from pw_client.core.quiz.constants import QUIZ_DETAILS_PATH


async def quiz_details(
    http: HTTPClient, *, token: str, quiz_id: list[str]
) -> httpx.Response:
    return await http.request(
        "POST",
        QUIZ_DETAILS_PATH,
        json={"testId": quiz_id},
        headers=build_headers(token=token),
    )
