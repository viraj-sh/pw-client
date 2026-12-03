from pw_client.core.clients.http import HTTPClient
from pw_client.core.quiz import endpoints, parsers
from pw_client.core.quiz.schema import QuizDetail


class QuizService:
    def __init__(self, http: HTTPClient):
        self._http = http

    async def quiz_details(self, token: str, quiz_id: list[str]) -> list[QuizDetail]:
        response = await endpoints.quiz_details(
            self._http, token=token, quiz_id=quiz_id
        )
        return parsers.parse_quiz_details(response)
