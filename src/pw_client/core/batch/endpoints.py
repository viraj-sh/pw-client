import httpx

from pw_client.core.batch.constants import (
    BATCH_DETAILS_PATH,
    BATCH_PATH,
    SUB_DETAILS_PATH,
)
from pw_client.core.clients.http import HTTPClient
from pw_client.core.constants import build_headers


async def batches(http: HTTPClient, *, token: str, page: int = 1) -> httpx.Response:
    return await http.request(
        "GET", BATCH_PATH, params={page: page}, headers=build_headers(token=token)
    )


async def batch_details(
    http: HTTPClient, *, token: str, batch_id: str
) -> httpx.Response:
    return await http.request(
        "GET",
        BATCH_DETAILS_PATH.format(batch_id=batch_id),
        headers=build_headers(token=token),
    )


async def sub_details(
    http: HTTPClient, *, token: str, batch_id: str, sub_id: str, page: int = 1
) -> httpx.Response:
    return await http.request(
        "GET",
        SUB_DETAILS_PATH.format(batch_id=batch_id, sub_id=sub_id),
        params={"page": page},
        headers=build_headers(token=token),
    )
