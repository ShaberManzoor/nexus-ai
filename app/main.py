from fastapi import FastAPI

from app.api.health import router as health_router
from app.core.config import Settings


def create_app(settings: Settings | None = None) -> FastAPI:
    config = settings if settings is not None else Settings()

    application = FastAPI(
        title=config.app_name,
        version=config.app_version,
        description=config.app_description,
        debug=config.debug,
    )

    application.state.settings = config

    application.include_router(health_router)

    return application


app = create_app()
