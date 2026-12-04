from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from pw_client.core.errors import AppError

_STATUS_MAP: dict[str, int] = {
    "invalid_credentials": 401,
    "session_expired": 401,
    "authentication_error": 401,
    "invalid_input": 422,
    "not_found": 404,
    "rate_limited": 429,
    "external_timeout": 504,
    "external_unavailable": 503,
    "invalid_response": 502,
    "config_error": 500,
    "app_not_started": 503,
}


async def _app_error_handler(
    request: Request,
    exc: Exception,
) -> JSONResponse:
    if not isinstance(exc, AppError):
        raise exc

    status = _STATUS_MAP.get(exc.code, 500)

    return JSONResponse(
        status_code=status,
        content={"error": exc.to_dict()},
    )


async def _unexpected_error_handler(request: Request, exc: Exception) -> JSONResponse:
    return JSONResponse(
        status_code=500,
        content={"error": {"code": "internal_error", "message": "Unexpected error"}},
    )


def register_exception_handlers(app: FastAPI) -> None:
    app.add_exception_handler(AppError, _app_error_handler)
    app.add_exception_handler(Exception, _unexpected_error_handler)
