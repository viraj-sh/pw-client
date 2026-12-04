from typing import Literal

import httpx

from pw_client.core.batch.schema import (
    BatchDetail,
    Batches,
    Fee,
    Lecture,
    Notes,
    Quiz,
    SubDetail,
    Subject,
    TeacherBrief,
)
from pw_client.core.clients.http import read_json
from pw_client.core.errors import InvalidResponse


def parse_batches(response: httpx.Response) -> list[Batches]:
    data = read_json(response)
    if response.status_code == 200:
        data = data.get("data")
        return [
            Batches(
                id=batch.get("_id"),
                cohort_id=batch.get("cohortId"),
                batch_category_id=batch.get("batchCategoryId"),
                batch_category_ids=batch.get("batchCategoryIds"),
                exam=batch.get("exam"),
                name=batch.get("name"),
                slug=batch.get("slug"),
                is_purchased=batch.get("isPurchased"),
                is_free=batch.get("isFree"),
                is_batch_plus=batch.get("isBatchPlusEnabled"),
                board=batch.get("board"),
                academic_level=batch.get("board"),
                start_date=batch.get("startDate"),
                end_date=batch.get("endDate"),
                expiry_date=batch.get("expiryDate"),
            )
            for batch in data
        ]
    else:
        raise InvalidResponse(
            f"batches: unexpected status {data.get('error').get('message')}"
        )


def parse_batch_details(response: httpx.Response) -> BatchDetail:
    data = read_json(response)
    if response.status_code == 200:
        data = data.get("data")
        subjects_list = []
        for sub in data.get("subjects", []):
            teachers = []
            for teacher in sub.get("teacherIds", []):
                teachers.append(
                    TeacherBrief(
                        id=teacher.get("_id"),
                        firstName=teacher.get("firstName"),
                        lastName=teacher.get("lastName"),
                        email=teacher.get("email"),
                    )
                )
            subjects_list.append(
                Subject(
                    id=sub.get("_id"),
                    subject=sub.get("subject"),
                    subject_id=sub.get("subjectId"),
                    slug=sub.get("slug"),
                    teachers=teachers,
                    tag_count=sub.get("tagCount"),
                    batch_id=sub.get("batchId"),
                    order=sub.get("displayOrder"),
                    lecture_count=sub.get("lectureCount"),
                )
            )
        fee_data = data.get("fee")
        fee_obj = (
            Fee(
                amount=fee_data.get("amount") if fee_data else None,
                discount=fee_data.get("discount") if fee_data else None,
                total=fee_data.get("total") if fee_data else None,
            )
            if fee_data
            else None
        )

        return BatchDetail(
            is_security_enabled=data.get("isBatchContentSecurityEnabled"),
            exam_year=data.get("examYear"),
            expiry_days=data.get("expiryDays"),
            fee=fee_obj,
            subjects=subjects_list,
        )
    else:
        raise InvalidResponse(
            f"batch_details: unexpected status {response.json().get('error').get('message')}"
        )


def parse_sub_details(response: httpx.Response) -> list[SubDetail]:
    data = read_json(response)
    if response.status_code == 200:
        data = data.get("data")
        return [
            SubDetail(
                id=topic.get("_id"),
                name=topic.get("name"),
                slug=topic.get("slug"),
                order=topic.get("displayOrder"),
                notes=topic.get("notes"),
                exercises=topic.get("exercises"),
                videos=topic.get("videos"),
                lecture_videos=topic.get("lectureVideos"),
            )
            for topic in data
        ]
    else:
        raise InvalidResponse(
            f"sub_details: unexpected status {data.get('error').get('message')}"
        )


def parse_chapter_details(
    response: httpx.Response,
    *,
    type: Literal["all", "notes", "lectures", "dpp_pdf", "dpp", "dpp_videos"],
) -> list[Notes | Lecture | Quiz]:
    data = read_json(response)

    if response.status_code == 200:
        if type == "notes":
            data_list = data.get("data", [])
            results = []

            for item in data_list:
                note_data = item.get("data", {})
                homework_ids = note_data.get("homeworkIds", [])

                if not homework_ids:
                    continue

                homework = homework_ids[0]
                attachments = homework.get("attachmentIds", [])
                attachment = attachments[-1] if attachments else None

                url = None
                if attachment:
                    url = attachment.get("baseUrl", "") + attachment.get("key", "")

                results.append(
                    Notes(
                        type=item.get("type"),
                        id=note_data.get("_id"),
                        status=note_data.get("status"),
                        is_dpp_notes=note_data.get("isDPPNotes"),
                        topic=homework.get("topic"),
                        note=homework.get("note"),
                        url=url,
                        file_name=attachment.get("name") if attachment else None,
                        created_at=(
                            attachment.get("createdAt") if attachment else None
                        ),
                    )
                )

            return results
        if type == "dpp_pdf":
            data_list = data.get("data", [])
            results = []

            for item in data_list:
                note_data = item.get("data", {})
                homework_ids = note_data.get("homeworkIds", [])
                if not homework_ids:
                    continue

                homework = homework_ids[0]
                attachments = homework.get("attachmentIds", []) or []

                # Try every attachment until we find one with a real `key`.
                # (First one is normally the DPP PDF, but be tolerant.)
                chosen = None
                for att in attachments:
                    if att.get("key"):
                        chosen = att
                        break
                if chosen is None and attachments:
                    chosen = attachments[0]

                url = None
                file_name = None
                created_at = None

                if chosen:
                    base_url = (chosen.get("baseUrl") or "").strip()
                    key = (chosen.get("key") or "").strip()

                    if base_url and key:
                        url = base_url.rstrip("/") + "/" + key.lstrip("/")
                    elif base_url:
                        url = base_url
                    elif key:
                        url = key

                    file_name = chosen.get("name")
                    created_at = chosen.get("createdAt")

                results.append(
                    Notes(
                        type=item.get("type"),
                        id=note_data.get("_id"),
                        status=note_data.get("status"),
                        is_dpp_notes=note_data.get("isDPPNotes"),
                        topic=homework.get("topic"),
                        note=homework.get("note"),
                        url=url,
                        file_name=file_name,
                        created_at=created_at,
                    )
                )

            return results
        elif type == "lectures" or type == "dpp_videos":
            data_list = data.get("data", [])
            return [
                Lecture(
                    type=item.get("type"),  # "LECTURE"
                    id=item.get("data", {}).get("_id"),
                    dpp_count=item.get("data", {}).get("dppCount"),
                    date=item.get("data", {}).get("date"),
                    topic=item.get("data", {}).get("topic"),
                    slug=item.get("data", {}).get("slug"),
                    status=item.get("data", {}).get("status"),
                    video_id=item.get("data", {}).get("videoDetails", {}).get("_id"),
                    video_name=item.get("data", {}).get("videoDetails", {}).get("name"),
                    video_url=item.get("data", {})
                    .get("videoDetails", {})
                    .get("videoUrl"),
                    duration=item.get("data", {})
                    .get("videoDetails", {})
                    .get("duration"),
                    is_drm_protectured=item.get("data", {})
                    .get("videoDetails", {})
                    .get("drmProtected"),
                    find_key=item.get("data", {})
                    .get("videoDetails", {})
                    .get("findKey"),
                )
                for item in data_list
            ]
        elif type == "all":
            data_list = data.get("data", [])
            results = []
            for item in data_list:
                item_type = item.get("type")
                if item_type in ("NOTES", "DPP_PDF"):
                    note = item
                    results.append(
                        Notes(
                            type=note.get("type"),
                            id=note.get("data", {}).get("_id"),
                            status=note.get("data", {}).get("status"),
                            is_dpp_notes=note.get("data", {}).get("isDPPNotes"),
                            topic=note["data"]["homeworkIds"][0].get("topic")
                            if note.get("data", {}).get("homeworkIds")
                            else None,
                            note=note["data"]["homeworkIds"][0].get("note")
                            if note.get("data", {}).get("homeworkIds")
                            else None,
                            url=f"{note['data']['homeworkIds'][0]['attachmentIds'][-1]['baseUrl']}{note['data']['homeworkIds'][0]['attachmentIds'][-1]['key']}",
                            file_name=(
                                note["data"]["homeworkIds"][0]["attachmentIds"][-1].get(
                                    "name"
                                )
                                if note.get("data", {}).get("homeworkIds")
                                and note["data"]["homeworkIds"][0].get("attachmentIds")
                                else None
                            ),
                            created_at=(
                                note["data"]["homeworkIds"][0]["attachmentIds"][-1].get(
                                    "createdAt"
                                )
                                if note.get("data", {}).get("homeworkIds")
                                and note["data"]["homeworkIds"][0].get("attachmentIds")
                                else None
                            ),
                        )
                    )
                elif item_type == "LECTURE":
                    results.append(
                        Lecture(
                            type=item.get("type"),
                            id=item.get("data", {}).get("_id"),
                            dpp_count=item.get("data", {}).get("dppCount"),
                            date=item.get("data", {}).get("date"),
                            topic=item.get("data", {}).get("topic"),
                            slug=item.get("data", {}).get("slug"),
                            status=item.get("data", {}).get("status"),
                            video_id=item.get("data", {})
                            .get("videoDetails", {})
                            .get("_id"),
                            video_name=item.get("data", {})
                            .get("videoDetails", {})
                            .get("name"),
                            video_url=item.get("data", {})
                            .get("videoDetails", {})
                            .get("videoUrl"),
                            duration=item.get("data", {})
                            .get("videoDetails", {})
                            .get("duration"),
                            is_drm_protectured=item.get("data", {})
                            .get("videoDetails", {})
                            .get("drmProtected"),
                            find_key=item.get("data", {})
                            .get("videoDetails", {})
                            .get("findKey"),
                        )
                    )
            return results
        elif type == "dpp":
            return [
                Quiz(
                    id=quiz.get("dppQuizDetails").get("test").get("_id"),
                    type=quiz.get("type"),
                    order=quiz.get("dppQuizDetails").get("test").get("displayOrder"),
                    name=quiz.get("dppQuizDetails").get("test").get("name"),
                    total_marks=quiz.get("dppQuizDetails")
                    .get("test")
                    .get("totalMarks"),
                    total_questions=quiz.get("dppQuizDetails")
                    .get("test")
                    .get("totalQuestions"),
                    max_duration=quiz.get("dppQuizDetails")
                    .get("test")
                    .get("totalQuestions"),
                    date=quiz.get("dppQuizDetails").get("test").get("createdAt"),
                    tag=quiz.get("dppQuizDetails").get("tag"),
                    is_reattempted=quiz.get("dppQuizDetails").get("isReattempted"),
                )
                for quiz in data.get("data")
            ]
    else:
        raise InvalidResponse(
            f"sub_details: unexpected status {data.get('error').get('message')}"
        )
