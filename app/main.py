from fastapi import FastAPI

from app.api.health import router as health_router

app = FastAPI(
    title="NexusAI", version="0.1.0", description="Enterprise AI Knowledge Platform"
)

app.include_router(health_router)
