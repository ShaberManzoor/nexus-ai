from fastapi.testclient import TestClient

from app.core.config import Settings
from app.main import create_app


def test_app_info() -> None:
    settings = Settings(
        app_name="NexusAI", app_version="0.1.0", environment="test", _env_file=None
    )

    with TestClient(create_app(settings)) as client:
        response = client.get("/api/v1/info")

    assert response.status_code == 200
    assert response.json() == {
        "name": "NexusAI",
        "version": "0.1.0",
    }


def test_app_info_with_custom_settings() -> None:
    settings = Settings(
        app_name="NexusAI Test",
        app_version="2.0.0",
        environment="test",
        _env_file=None,
    )

    with TestClient(create_app(settings)) as client:
        response = client.get("/api/v1/info")

    assert response.status_code == 200
    assert response.json() == {
        "name": "NexusAI Test",
        "version": "2.0.0",
    }
