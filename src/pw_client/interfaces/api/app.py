from pw_client.interfaces.api.errors import register_exception_handlers
from fastapi import FastAPI
from contextlib import asynccontextmanager
from pw_client.core.api import App
from pw_client.core.config import Settings
from pw_client import __version__
from fastapi.middleware.cors import CORSMiddleware

@asynccontextmanager
async def lifespan(app: FastAPI):
    core = App(Settings())
    await core.start()
    app.state.core = core
    try:
        yield
    finally:
        await core.close()


def create_app() -> FastAPI:
    app = FastAPI(
        title="pw-client",
        version=__version__,
        lifespan=lifespan
    )
    app.add_middleware(
        CORSMiddleware,
        allow_origins = ["*"],
        allow_methods=["*"],
        allow_headers=["*"]
    )
    register_exception_handlers(app)
    return app

app = create_app()
