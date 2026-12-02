import httpx

from pw_client.core.batch.schema import (
    BatchDetail,
    Batches,
    Fee,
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
