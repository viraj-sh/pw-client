from pw_client.core.auth import endpoints, parsers
from pw_client.core.auth.schema import RefreshToken, Token
from pw_client.core.clients.http import HTTPClient


class AuthService:
    def __init__(self, http: HTTPClient) -> None:
        self._http = http

    async def token(self, *, mobile_no: str, otp: str) -> Token:
        response = await endpoints.token(self._http, mobile_no=mobile_no, otp=otp)
        return parsers.parse_token(response)

    async def verify_token(self, *, token: str) -> bool:
        response = await endpoints.verify_token(self._http, token=token)
        return parsers.parse_verify_token(response)

    async def refresh_token(self, *, refresh_token: str) -> RefreshToken:
        response = await endpoints.refresh_token(
            self._http, refresh_token=refresh_token
        )
        return parsers.parse_refresh_token(response)

    async def exchange_token(self, *, token: str) -> Token:
        response = await endpoints.exchange_token(self._http, token=token)
        return parsers.parse_exchange_token(response)

    async def logout(self, *, token: str) -> bool:
        response = await endpoints.logout(self._http, token=token)
        return parsers.parse_logout(response)
