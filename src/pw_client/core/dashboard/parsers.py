import httpx

from pw_client.core.clients.http import read_json
from pw_client.core.dashboard.schemas import BatchStats, QuizStats, SubStats
from pw_client.core.errors import InvalidResponse


def _unwrap(entry: dict) -> dict:
    value = entry.get("value") or {}
    if isinstance(value.get("value"), dict):
        return value["value"]
    return value


def parse_batch_stats(response: httpx.Response) -> BatchStats:
    data = read_json(response)
    if response.status_code == 200:
        return BatchStats(
            completed_chapter=response.json().get("data").get("completedChapter"),
            completed_lectures=response.json().get("data").get("completedChapter"),
            total_watch_time=response.json().get("data").get("totalWatchTime"),
            total_chapters=response.json().get("data").get("completedChapter"),
            total_lectures=response.json().get("data").get("completedChapter"),
        )
    else:
        raise InvalidResponse(
            f"batch_stats: invalid response {data.get('error').get('message')}"
        )


def parse_sub_stats(response: httpx.Response) -> list[SubStats]:
    data = read_json(response)
    if response.status_code == 200:
        return [
            SubStats(
                completed_chapter=sub.get("completedChapter"),
                completed_lectures=sub.get("completedLectures"),
                sub_id=sub.get("subjectId").get("_id"),
                sub_name=sub.get("subjectId").get("name"),
                total_watch_time=sub.get("totalWatchTime"),
                total_chapters=sub.get("totalChapters"),
                total_lectures=sub.get("totalLectures"),
            )
            for sub in data.get("data")
        ]
    else:
        raise InvalidResponse(
            f"sub_stats: invalid response {data.get('error').get('message')}"
        )


def parse_quiz_stats(response: httpx.Response) -> list[QuizStats]:
    data = read_json(response)
    if response.status_code == 200:
        return [
            QuizStats(
                type=entry.get("key"),
                relation_id=inner.get("relationId"),
                relation_type=inner.get("relationType"),
                accuracy=inner.get("accuracy"),
                avg_score=inner.get("averageScore"),
                total_marks=inner.get("totalMarks"),
                marks_obtained=inner.get("marksObtained"),
                total_questions=inner.get("totalQuestion"),
                correct_questions=inner.get("correctQuestions"),
                attempt_questions=inner.get("attemptedQuestions"),
                completed_quiz=inner.get("completedQuiz"),
                total_quiz=entry.get("value", {}).get("totalQuiz"),
                is_result_generated=inner.get("isResultGenerated"),
            )
            for entry in data.get("data") or []
            for inner in [_unwrap(entry)]
        ]

    else:
        raise InvalidResponse(
            f"quiz_stats: invalid response {data.get('error').get('message')}"
        )
