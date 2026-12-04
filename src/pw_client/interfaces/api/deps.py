from fastapi import Depends, Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from pw_client.core.api import App
from pw_client.core.errors import AuthenticationError

http_bearer = HTTPBearer()


def get_app(request: Request) -> App:
    return request.app.state.core


async def get_session_token(
    credentials: HTTPAuthorizationCredentials = Depends(http_bearer),
    app: App = Depends(get_app),
) -> str:
    if not credentials or credentials.scheme.lower() != "bearer":
        raise AuthenticationError("Missing or malformed bearer token")
    token = credentials.credentials
    if not await app.auth.verify_token(token=token):
        raise AuthenticationError("Invalid or expired token")
    return token
