import httpx
from pydantic import Field

from pw_client.core.auth.constants import (
    EXCHANGE_TOKEN_PATH,
    LOGOUT_PATH,
    REFRESH_TOKEN_PATH,
    TOKEN_PATH,
    VERIFY_TOKEN_PATH,
)
from pw_client.core.clients.http import HTTPClient
from pw_client.core.constants import ORGID, TOKEN_PAYLOAD_BASE, build_headers


async def token(
    http: HTTPClient, *, mobile_no: str, otp: str = Field(min_length=6)
) -> httpx.Response:
    return await http.request(
        "POST",
        TOKEN_PATH,
        json={
            "username": mobile_no,
            "otp": otp,
            "client_id": "system-admin",
            "client_secret": ":",
            "grant_type": "password",
            "latitude": 0,
            "longitude": 0,
            "organizationId": ORGID,
        },
        headers=build_headers(),
        idempotent=False,
    )


async def verify_token(http: HTTPClient, *, token: str) -> httpx.Response:
    return await http.request(
        "POST", VERIFY_TOKEN_PATH, headers=build_headers(token=token)
    )


async def refresh_token(http: HTTPClient, *, refresh_token: str) -> httpx.Response:
    return await http.request(
        "POST",
        REFRESH_TOKEN_PATH,
        json={**TOKEN_PAYLOAD_BASE, "refresh_token": refresh_token},
        headers=build_headers(),
    )


async def exchange_token(http: HTTPClient, *, token: str) -> httpx.Response:
    return await http.request(
        "GET", EXCHANGE_TOKEN_PATH, headers=build_headers(token=token)
    )


async def logout(http: HTTPClient, *, token: str) -> httpx.Response:
    return await http.request("POST", LOGOUT_PATH, headers=build_headers(token=token))
