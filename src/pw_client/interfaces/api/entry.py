import sys


def run() -> None:
    try:
        import uvicorn
    except ModuleNotFoundError as exc:
        if exc.name == "uvicorn":
            sys.exit(
                "Missing API server dependency. Install: "
                "uv pip install 'pw-client[api]' uvicorn"
            )
        raise
    try:
        from pw_client.core.config import Settings
        from pw_client.interfaces.api.app import app
    except ModuleNotFoundError as exc:
        if exc.name == "uvicorn":
            sys.exit(
                "Missing API server dependency. Install: "
                "uv pip install 'pw-client[api]'"
            )
        raise

    settings = Settings()
    uvicorn.run(app, host=settings.api_host, port=settings.api_port)
