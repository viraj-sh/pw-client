from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from pw_client import __version__
from pw_client.core.api import App
from pw_client.core.config import Settings
from pw_client.interfaces.api.errors import register_exception_handlers
from pw_client.interfaces.api.routes.announcement import router as announcement_router
from pw_client.interfaces.api.routes.auth import router as auth_router
from pw_client.interfaces.api.routes.batch import router as batch_router
from pw_client.interfaces.api.routes.dashboard import router as dashboard_router
from pw_client.interfaces.api.routes.quiz import router as quiz_router
from pw_client.interfaces.api.routes.system import router as system_router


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
    app = FastAPI(title="pw-client", version=__version__, lifespan=lifespan)
    app.add_middleware(
        CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"]
    )
    register_exception_handlers(app)
    app.include_router(system_router, prefix="/api", tags=["System"])
    app.include_router(auth_router, prefix="/api/auth", tags=["Auth"])
    app.include_router(batch_router, prefix="/api/batch", tags=["Batch"])
    app.include_router(quiz_router, prefix="/api/quiz", tags=["Quiz"])
    app.include_router(
        announcement_router, prefix="/api/announcement", tags=["Announcement"]
    )
    app.include_router(dashboard_router, prefix="/api/dashboard", tags=["Dashboard"])
    return app


app = create_app()
