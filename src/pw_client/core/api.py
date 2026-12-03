from contextlib import AsyncExitStack

from pw_client.core import lifecycle
from pw_client.core.announcement.service import AnnouncementService
from pw_client.core.auth import AuthService
from pw_client.core.batch import BatchService
from pw_client.core.config import Settings
from pw_client.core.dashboard.service import DashboardService
from pw_client.core.errors import AppNotStarted
from pw_client.core.quiz.service import QuizService


class App:
    def __init__(self, config: Settings | None = None) -> None:
        self.config = config or Settings()
        self._stack = AsyncExitStack()
        self._started = False

        self._auth: AuthService | None = None
        self._batch: BatchService | None = None
        self._dashboard: DashboardService | None = None
        self._quiz: QuizService | None = None
        self._announcement: AnnouncementService | None = None

    @property
    def auth(self) -> AuthService:
        if not self._started or self._auth is None:
            raise AppNotStarted("App not started")
        return self._auth

    @property
    def batch(self) -> BatchService:
        if not self._started or self._batch is None:
            raise AppNotStarted("App not started")
        return self._batch

    @property
    def dashboard(self) -> DashboardService:
        if not self._started or self._dashboard is None:
            raise AppNotStarted("App not started")
        return self._dashboard

    @property
    def quiz(self) -> QuizService:
        if not self._started or self._quiz is None:
            raise AppNotStarted("App not started")
        return self._quiz

    @property
    def announcement(self) -> AnnouncementService:
        if not self._started or self._announcement is None:
            raise AppNotStarted("App not started")
        return self._announcement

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
        self._batch = BatchService(res.http)
        self._dashboard = DashboardService(res.http)
        self._quiz = QuizService(res.http)
        self._announcement = AnnouncementService(res.http)
        return self

    async def close(self) -> None:
        if self._started:
            self._started = False
            await self._stack.aclose()

    async def health(self) -> dict[str, bool]:
        http_ok = self._started and self._http.is_started
        return {"http": http_ok}
