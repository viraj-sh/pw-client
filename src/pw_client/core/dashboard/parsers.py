import httpx

from pw_client.core.clients.http import read_json
from pw_client.core.dashboard.schemas import BatchStats, SubStats
from pw_client.core.errors import InvalidResponse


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
