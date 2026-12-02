import httpx

from pw_client.core.clients.http import read_json
from pw_client.core.dashboard.schemas import BatchStats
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
