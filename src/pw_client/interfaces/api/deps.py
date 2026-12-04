from fastapi import Depends, Request
from fastapi.openapi.models import HTTPBearer
from fastapi.security import HTTPAuthorizationCredentials

from pw_client.core.api import App
from pw_client.core.errors import AuthenticationError

http_bearer = HTTPBearer()


def get_app(request: Request) -> App:
    return request.app.state.core


async def get_session_token(
    credentials: HTTPAuthorizationCredentials = Depends(http_bearer),
) -> str:
    if not credentials or credentials.scheme.lower() != "bearer":
        raise AuthenticationError("Missing or malformed bearer token")
    token = credentials.credentials
    if not token:
        raise AuthenticationError("Missing Bearer token")
    return token
