from pw_client.core.clients.http import HTTPClient
from pw_client.core.quiz import endpoints, parsers
from pw_client.core.quiz.schema import QuizDetail, QuizResult


class QuizService:
    def __init__(self, http: HTTPClient):
        self._http = http

    async def quiz_details(self, token: str, quiz_id: list[str]) -> list[QuizDetail]:
        response = await endpoints.quiz_details(
            self._http, token=token, quiz_id=quiz_id
        )
        return parsers.parse_quiz_details(response)

    async def quiz_result(self, token: str, test_mapping_id: str) -> QuizResult:
        response = await endpoints.quiz_result(
            self._http, token=token, test_mapping_id=test_mapping_id
        )
        return parsers.parse_quiz_result(response, test_mapping_id=test_mapping_id)
