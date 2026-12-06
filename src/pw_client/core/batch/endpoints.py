from pathlib import Path
from typing import Literal

import httpx

from pw_client.core.batch.constants import (
    BATCH_DETAILS_PATH,
    BATCH_PATH,
    CHAPTER_DETAILS_PATH,
    DPP_LIST_PATH,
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


async def chapter_details(
    http: HTTPClient,
    *,
    token: str,
    batch_id: str,
    sub_id: str,
    chapter_id: str,
    skip: int = 0,
    limit: int = 20,
    page: int = 1,
    type: Literal["all", "notes", "lectures", "dpp_pdf", "dpp", "dpp_videos"] = "all",
) -> httpx.Response:
    if type == "dpp":
        url = DPP_LIST_PATH
        params = {
            "page": page,
            "limit": limit,
            "batchId": batch_id,
            "batchSubjectId": sub_id,
            "chapterId": chapter_id,
            "dppType": "ALL",
        }
    else:
        url = CHAPTER_DETAILS_PATH.format(batch_id=batch_id, sub_id=sub_id)
        params = {
            "skip": skip,
            "limit": limit,
            "contentType": type.upper(),
            "tagId": chapter_id,
            "contentFilter": "ALL",
        }
    return await http.request(
        "GET", url=url, params=params, headers=build_headers(token=token)
    )


async def download_document(http: HTTPClient, *, url: str, dest: Path) -> None:
    await http.download_to_file(url, dest)
