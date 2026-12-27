import pytest
from pydantic import ValidationError

from app.core.config import Settings
from app.main import create_app


def test_environment_variable_override(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("NEXUS_DEBUG", "true")

    settings = Settings()

    assert settings.debug is True


def test_invalid_environment(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("NEXUS_ENVIRONMENT", "invalid")

    with pytest.raises(ValidationError):
        Settings()


def test_application_factory() -> None:
    settings = Settings(
        app_name="NexusAI Test",
        environment="test",
        debug=False,
    )

    application = create_app(settings)

    assert application.title == "NexusAI Test"
    assert application.state.settings is settings
    assert application.debug is False
