from pw_client.core.clients.http import HTTPClient
from pw_client.core.dashboard import endpoints, parsers
from pw_client.core.dashboard.schemas import BatchStats


class DashboardService:
    def __init__(self, http: HTTPClient):
        self._http = http

    async def batch_stats(self, token: str, batch_id: str) -> BatchStats:
        response = await endpoints.batch_stats(
            self._http, token=token, batch_id=batch_id
        )
        return parsers.parse_batch_stats(response)
