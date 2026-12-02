import httpx

from pw_client.core.clients.http import HTTPClient
from pw_client.core.constants import build_headers
from pw_client.core.dashboard.constants import (
    BATCH_STATS_PATH,
    QUIZ_STATS_PATH,
    SUB_STATS_PATH,
)


async def batch_stats(http: HTTPClient, *, token: str, batch_id: str) -> httpx.Response:
    return await http.request(
        "GET",
        BATCH_STATS_PATH,
        params={"batchId": batch_id},
        headers=build_headers(token=token),
    )


async def sub_stats(http: HTTPClient, *, token: str, batch_id: str) -> httpx.Response:
    return await http.request(
        "GET",
        SUB_STATS_PATH,
        params={"batchId": batch_id},
        headers=build_headers(token=token),
    )


async def quiz_stats(
    http: HTTPClient,
    *,
    token: str,
    batch_id: str,
) -> httpx.Response:
    return await http.request(
        "GET",
        QUIZ_STATS_PATH,
        params={"batchId": batch_id},
        headers=build_headers(token=token),
    )
