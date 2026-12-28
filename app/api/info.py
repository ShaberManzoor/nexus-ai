from fastapi import APIRouter
from pydantic import BaseModel

from app.api.dependencies import SettingsDep

router = APIRouter(tags=["Application"])


class AppInfoResponse(BaseModel):
    name: str
    version: str


@router.get("/info")
def get_app_info(settings: SettingsDep) -> AppInfoResponse:
    return AppInfoResponse(name=settings.app_name, version=settings.app_version)
