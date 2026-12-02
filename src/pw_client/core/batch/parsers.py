import httpx

from pw_client.core.batch.schema import Batches
from pw_client.core.clients.http import read_json
from pw_client.core.errors import InvalidResponse


def parse_batches(response: httpx.Response) -> list[Batches]:
    data = read_json(response)
    if response.status_code == 200:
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
            for batch in data.get("data")
        ]
    else:
        raise InvalidResponse(
            f"batches: unexpected status {response.json().get('error').get('message')}"
        )
