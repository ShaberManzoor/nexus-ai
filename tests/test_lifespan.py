import logging

import pytest
from fastapi.testclient import TestClient

from app.core.config import Settings
from app.main import create_app


def test_application_lifespan(
    caplog: pytest.LogCaptureFixture,
) -> None:
    caplog.set_level(logging.INFO, logger="app.core.lifespan")

    settings = Settings(
        environment="test",
        _env_file=None,
    )

    with TestClient(create_app(settings)) as client:
        assert "Application starting" in caplog.messages
        assert "Application shutting down" not in caplog.messages

        response = client.get("/health")
        assert response.status_code == 200

    assert "Application shutting down" in caplog.messages
