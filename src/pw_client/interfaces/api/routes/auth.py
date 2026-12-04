from fastapi import APIRouter, Depends, Security

from pw_client.core.api import App
from pw_client.core.auth.schema import RefreshToken, Token
from pw_client.core.errors import AuthenticationError
from pw_client.interfaces.api.deps import get_app, get_session_token
from pw_client.interfaces.api.schema import RefreshRequest, TokenRequest

router = APIRouter()


@router.post("/token", response_model=Token)
async def token(body: TokenRequest, app: App = Depends(get_app)) -> Token:
    """Authenticate using a mobile number and OTP, returning an access token."""
    return await app.auth.token(mobile_no=body.mobile_no, otp=body.otp)


@router.post("/verify")
async def verify_token(token: str = Security(get_session_token)) -> dict[str, bool]:
    """Verify the validity of the provided session token."""
    return {"valid": True}


@router.post("/refresh", response_model=RefreshToken)
async def refresh_token(body: RefreshRequest, app: App = Depends(get_app)):
    """Refresh an expired access token using a valid refresh token."""
    return await app.auth.refresh_token(refresh_token=body.refresh_token)


@router.post("/exchange", response_model=Token)
async def exchange_token(
    token: str = Security(get_session_token), app: App = Depends(get_app)
) -> Token:
    """Exchange a session token for an API access token."""
    return await app.auth.exchange_token(token=token)


@router.post("/logout")
async def logout(
    token: str = Security(get_session_token), app: App = Depends(get_app)
) -> dict[str, bool]:
    """Invalidate the current session token and terminate the authenticated session."""
    if not await app.auth.logout(token=token):
        raise AuthenticationError("Logout falied")
    return {"success": True}
