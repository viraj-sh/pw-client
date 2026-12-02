import httpx

from pw_client.core.batch.constants import BATCH_PATH
from pw_client.core.clients.http import HTTPClient
from pw_client.core.constants import build_headers


async def batches(http: HTTPClient, token: str, page: int = 1) -> httpx.Response:
    return await http.request(
        "GET", BATCH_PATH, params={page: page}, headers=build_headers(token=token)
    )
