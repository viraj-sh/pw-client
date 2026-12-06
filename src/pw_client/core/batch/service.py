from pathlib import Path
from typing import Literal

from pw_client.core.batch import endpoints, parsers
from pw_client.core.batch.schema import (
    BatchDetail,
    Batches,
    DownloadedDocument,
    Lecture,
    Notes,
    Quiz,
    SubDetail,
)
from pw_client.core.clients.http import HTTPClient


class BatchService:
    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    async def batches(self, *, token: str) -> list[Batches]:
        response = await endpoints.batches(self._http, token=token)
        return parsers.parse_batches(response)

    async def batch_details(self, *, token: str, batch_id: str) -> BatchDetail:
        response = await endpoints.batch_details(
            self._http, token=token, batch_id=batch_id
        )
        return parsers.parse_batch_details(response)

    async def sub_details(
        self, *, token: str, batch_id: str, sub_id: str
    ) -> list[SubDetail]:
        response = await endpoints.sub_details(
            self._http, token=token, batch_id=batch_id, sub_id=sub_id
        )
        return parsers.parse_sub_details(response)

    async def chapter_details(
        self,
        *,
        token: str,
        batch_id: str,
        sub_id: str,
        chapter_id: str,
        skip: int = 0,
        limit: int = 20,
        page: int = 1,
        type: Literal[
            "all", "notes", "lectures", "dpp_pdf", "dpp", "dpp_videos"
        ] = "all",
    ) -> list[Notes | Lecture | Quiz]:
        response = await endpoints.chapter_details(
            self._http,
            token=token,
            batch_id=batch_id,
            sub_id=sub_id,
            chapter_id=chapter_id,
            skip=skip,
            limit=limit,
            page=page,
            type=type,
        )
        return parsers.parse_chapter_details(response, type=type)

    async def download_document(self, *, url: str, dest: Path) -> DownloadedDocument:
        await endpoints.download_document(self._http, url=url, dest=dest)
        resolved = dest.resolve()
        return DownloadedDocument(
            url=url,
            file_name=dest.name,
            path=str(resolved),
            size_bytes=resolved.stat().st_size,
            content_type=None,
        )
