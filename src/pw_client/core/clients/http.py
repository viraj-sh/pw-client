import http.cookiejar

import httpx

from pw_client.core.config import Settings


class NullCookieJar(http.cookiejar.CookieJar):
    def set_cookie(self, cookie, *args, **kwargs):
        pass

    def extract_cookies(self, response, request, *args, **kwargs):
        pass


class HTTPClient:
    def __init__(self, config: Settings) -> None:
        self._config = config
        self._client: httpx.AsyncClient | None = None

    @property
    def is_started(self) -> bool:
        return self._client is not None

    async def start(self) -> None:
        if self._client is not None:
            return
        self._client = httpx.AsyncClient(
            cookies=NullCookieJar(),
            timeout=httpx.Timeout(
                connect=self._config.http_connect_timeout,
                read=self._config.http_read_timeout,
                write=self._config.http_write_timeout,
                pool=self._config.http_pool_timeout,
            ),
            limits=httpx.Limits(
                max_connections=self._config.http_max_connections,
                max_keepalive_connections=self._config.http_max_keepalive,
                keepalive_expiry=self._config.http_keepalive_expiry,
            ),
            follow_redirects=True,
        )

    async def close(self) -> None:
        if self._client is None:
            return
        await self._client.aclose()
        self._client = None
