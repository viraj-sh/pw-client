from pw_client.core.config import Settings
from contextlib import AsyncExitStack
from pw_client.core import lifecycle
from pw_client.core.auth import AuthService
from pw_client.core.errors import AppNotStarted
class App:
    def __init__(self, config: Settings | None = None) -> None:
        self.config = config or Settings()
        self._stack = AsyncExitStack()
        self._started = False

        self._auth: AuthService | None = None

    @property
    def auth(self) -> AuthService:
        if not self._started or self._auth is None:
            raise AppNotStarted("App not started")
        return self._auth

    async def start(self) -> "App":
        if self._started:
            return self
        try:
            res = await lifecycle.start(self.config, self._stack)
        except BaseException:
            await self._stack.aclose()
            raise
        self._http = res.http
        self._started = True
        self._auth = AuthService(res.http)
        return self

    async def close(self) -> None:
        if self._started:
            self._started = False
            await self._stack.aclose()

    async def health(self) -> dict[str, bool]:
        http_ok = self._started and self._http.is_started
        return {"http": http_ok}
