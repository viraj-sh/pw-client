import httpx

from pw_client.core.auth.schema import RefreshToken, Token, User
from pw_client.core.clients.http import read_json
from pw_client.core.errors import (
    InvalidCredentials,
    InvalidResponse,
    PreconditionFailed,
)


def parse_token(response: httpx.Response) -> Token:
    data = read_json(response)
    if response.status_code == 412:
        raise PreconditionFailed(
            f"token: unexpected status {response.status_code} -> {data.get('error').get('message') or {}}"
        )
    elif response.status_code == 200 and data.get("success") is True:
        return Token(
            access_token=data.get("data").get("access_token"),
            refresh_token=data.get("data").get("refresh_token"),
            expires_in=data.get("data").get("expires_in"),
            user=User(
                firstName=data.get("data").get("user").get("firstName"),
                lastName=data.get("data").get("user").get("lastName"),
                email=data.get("data").get("user").get("email"),
            ),
        )
    else:
        raise InvalidResponse(
            f"token: unexpected status {response.status_code} -> {data.get('error').get('message') or {}}"
        )


def parse_verify_token(response: httpx.Response) -> bool:
    if response.status_code not in (200, 401):
        raise InvalidResponse(f"verify_token: unexpected status {response.status_code}")
    data = read_json(response)
    return response.status_code == 200 and data.get("success") is True


def parse_refresh_token(response: httpx.Response) -> RefreshToken:
    data = read_json(response)
    if response.status_code == 412:
        raise PreconditionFailed(
            f"refresh_token: {response.status_code} -> {data.get('error').get('message') or {}}"
        )
    elif response.status_code == 401:
        raise InvalidCredentials(
            f"refresh_token: {response.status_code} -> {data.get('error').get('message') or {}}"
        )
    elif response.status_code == 200:
        return RefreshToken(
            access_token=data.get("data").get("access_token"),
            refresh_token=data.get("data").get("refresh_token"),
            expires_in=data.get("data").get("expires_in"),
        )
    else:
        raise InvalidResponse(
            f"refresh_token: {response.status_code} {response.status_code}"
        )


def parse_exchange_token(response: httpx.Response) -> Token:
    data = read_json(response)
    if response.status_code == 412:
        raise PreconditionFailed(
            f"exchange_token: unexpected status {data.get('error').get('message') or {}}"
        )
    elif response.status_code == 401:
        raise InvalidCredentials(
            f"exchange_token: {data.get('error').get('message') or {}}"
        )
    elif response.status_code == 200 and data.get("success") is True:
        return Token(
            access_token=data.get("data").get("access_token"),
            refresh_token=data.get("data").get("refresh_token"),
            expires_in=data.get("data").get("expires_in"),
            user=User(
                firstName=data.get("data").get("user").get("firstName"),
                lastName=data.get("data").get("user").get("lastName"),
                email=data.get("data").get("user").get("email"),
            ),
        )
    else:
        raise InvalidResponse(
            f"exchange_token: unexpected status {response.status_code}"
        )


def parse_logout(response: httpx.Response) -> bool:
    data = read_json(response)
    return response.status_code == 200 and data.get("success") is True
