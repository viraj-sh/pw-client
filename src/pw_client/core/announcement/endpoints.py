import httpx

from pw_client.core.announcement.constants import ANNOUNCEMENT_PATH
from pw_client.core.clients.http import HTTPClient
from pw_client.core.constants import build_headers


async def announcement(
    http: HTTPClient, *, token: str, batch_id: str, page: int = 1
) -> httpx.Response:
    return await http.request(
        "GET",
        ANNOUNCEMENT_PATH.format(batch_id=batch_id),
        params={"page": page},
        headers=build_headers(token=token),
    )
