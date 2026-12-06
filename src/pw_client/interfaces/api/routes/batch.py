from pathlib import Path
from typing import Literal

from fastapi import APIRouter, Depends, Security

from pw_client.core.api import App
from pw_client.core.batch import BatchDetail, SubDetail
from pw_client.core.batch.schema import (
    Batches,
    DownloadedDocument,
    Lecture,
    Notes,
    Quiz,
)
from pw_client.interfaces.api.deps import get_app, get_session_token

router = APIRouter()


@router.get("/download")
async def download_document(
    url: str,
    file_name: str,
    dest: Path = Path("./downloads"),
    app: App = Depends(get_app),
) -> DownloadedDocument:
    """Download a chapter document (PDF) from its static URL and save it under the downloads directory."""
    return await app.batch.download_document(url=url, dest=dest / file_name)


@router.get("/", response_model=list[Batches])
async def batch(
    token: str = Security(get_session_token), app: App = Depends(get_app)
) -> list[Batches]:
    """Retrieve all batches available to the authenticated user."""
    return await app.batch.batches(token=token)


@router.get("/{batch_id}", response_model=BatchDetail)
async def batch_details(
    batch_id: str, token: str = Security(get_session_token), app: App = Depends(get_app)
):
    """Retrieve detailed information about a specific batch."""
    return await app.batch.batch_details(token=token, batch_id=batch_id)


@router.get("/{batch_id}/{sub_id}", response_model=list[SubDetail])
async def sub_details(
    batch_id: str,
    sub_id: str,
    token: str = Security(get_session_token),
    app: App = Depends(get_app),
) -> list[SubDetail]:
    """Retrieve the subjects available in a specific batch."""
    return await app.batch.sub_details(token=token, batch_id=batch_id, sub_id=sub_id)


@router.get(
    "/{batch_id}/{sub_id}/{chapter_id}",
    response_model=list[Notes | Lecture | Quiz],
)
async def chapter_details(
    batch_id: str,
    sub_id: str,
    chapter_id: str,
    token: str = Security(get_session_token),
    app: App = Depends(get_app),
    skip: int = 0,
    limit: int = 20,
    page: int = 1,
    type: Literal["all", "notes", "lectures", "dpp_pdf", "dpp", "dpp_videos"] = "all",
) -> list[Notes | Lecture | Quiz]:
    """Retrieve chapter content, including notes, lectures, and quizzes, with pagination and optional content-type filtering."""
    return await app.batch.chapter_details(
        token=token,
        batch_id=batch_id,
        sub_id=sub_id,
        chapter_id=chapter_id,
        skip=skip,
        limit=limit,
        page=page,
        type=type,
    )
