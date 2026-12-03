import httpx

from pw_client.core.clients.http import read_json
from pw_client.core.errors import InvalidResponse
from pw_client.core.quiz.schema import QuizDetail


def parse_quiz_details(response: httpx.Response) -> list[QuizDetail]:
    data = read_json(response)
    if response.status_code == 201:
        return [
            QuizDetail(
                id=test.get("exerciseId").get("_id"),
                name=test.get("exerciseId").get("name"),
                total_attempts=test.get("exerciseId").get("totalAttempts"),
                difficulty_level=test.get("exerciseId").get("difficultyLevel"),
                slug=test.get("exerciseId").get("slug"),
                status=test.get("exerciseId").get("visibleStatus"),
                student_count=test.get("exerciseId").get("studentCount"),
                student_mapping_id=test.get("testStudentMapping").get("_id"),
                student_mapping_status=test.get("testStudentMapping").get(
                    "testActivityStatus"
                ),
                student_mapping_source=test.get("testStudentMapping").get("testSource"),
                tag1=test.get("tag1"),
                tag2=test.get("tag2"),
            )
            for test in data.get("data")
        ]
    else:
        raise InvalidResponse(
            f"quiz_details: unexpected status {data.get('error').get('message')}"
        )
