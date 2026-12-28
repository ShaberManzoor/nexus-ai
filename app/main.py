from fastapi import FastAPI

from app.api.health import router as health_router
from app.api.info import router as info_router
from app.core.config import Settings
from app.core.lifespan import lifespan


def create_app(settings: Settings | None = None) -> FastAPI:
    config = settings if settings is not None else Settings()

    application = FastAPI(
        title=config.app_name,
        version=config.app_version,
        description=config.app_description,
        debug=config.debug,
        lifespan=lifespan,
    )

    application.state.settings = config

    application.include_router(health_router)
    application.include_router(info_router, prefix="/api/v1")

    return application


app = create_app()
