from pw_client.core.batch import endpoints, parsers
from pw_client.core.batch.schema import BatchDetail, Batches, SubDetail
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
