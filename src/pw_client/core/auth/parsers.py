import httpx

from pw_client.core.auth.schema import Token, User
from pw_client.core.clients.http import read_json
from pw_client.core.errors import InvalidResponse, PreconditionFailed


def parse_token(response: httpx.Response) -> Token:
    data = read_json(response)
    if response.status_code == 412:
        raise PreconditionFailed(
            f"Token: unexpected status {data.get('error').get('message') or {}}"
        )
    elif response.status_code == 200 and data.get("success") is True:
        return Token(
            access_token=data.get("data").get("access_token"),
            refresh_token=data.get("data").get("refresh_token"),
            expires_in=str(data.get("data").get("expires_in")),
            user=User(
                firstName=data.get("data").get("user").get("firstName"),
                lastName=data.get("data").get("user").get("lastName"),
                email=data.get("data").get("user").get("email"),
            ),
        )
    else:
        raise InvalidResponse(f"token: unexpected status {response.status_code}")


def parse_verify_token(response: httpx.Response) -> bool:
    if response.status_code not in (200, 401):
        raise InvalidResponse(f"verify_token: unexpected status {response.status_code}")
    data = read_json(response)
    return response.status_code == 200 and data.get("success") is True
