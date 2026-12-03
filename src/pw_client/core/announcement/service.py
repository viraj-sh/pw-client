from pw_client.core.announcement import endpoints, parsers
from pw_client.core.announcement.schemas import Annoucement
from pw_client.core.clients.http import HTTPClient


class AnnouncementService:
    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    async def announcement(
        self, *, token: str, batch_id: str, page: int = 1
    ) -> list[Annoucement]:
        response = await endpoints.announcement(
            self._http, token=token, batch_id=batch_id, page=page
        )
        return parsers.parse_annoucement(response)
