import httpx

from pw_client.core.announcement.schemas import Annoucement
from pw_client.core.clients.http import read_json
from pw_client.core.errors import InvalidResponse


def parse_annoucement(response: httpx.Response) -> list[Annoucement]:
    data = read_json(response)
    if response.status_code == 200:
        return [
            Annoucement(
                id=ann.get("_id"),
                heading=ann.get("heading"),
                announcement=ann.get("announcement"),
                type=ann.get("type"),
                schedule_time=ann.get("scheduleTime"),
                use_case=ann.get("announcementUseCase"),
                url=f"{ann.get('attachment').get('baseUrl')}{ann.get('attachment').get('key')}",
            )
            for ann in data.get("data")
        ]
    else:
        raise InvalidResponse(
            f"annoucement: invalid response {data.get('error').get('message')}"
        )
