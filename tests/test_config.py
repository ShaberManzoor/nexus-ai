import pytest
from pydantic import ValidationError

from app.core.config import Settings
from app.main import create_app


def test_environment_variable_override(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("NEXUS_DEBUG", "true")

    settings = Settings(_env_file=None)

    assert settings.debug is True


def test_invalid_environment(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("NEXUS_ENVIRONMENT", "invalid")

    with pytest.raises(ValidationError):
        Settings(_env_file=None)


def test_application_factory() -> None:
    settings = Settings(
        app_name="NexusAI Test",
        environment="test",
        debug=False,
        _env_file=None,
    )

    application = create_app(settings)

    assert application.title == "NexusAI Test"
    assert application.state.settings is settings
    assert application.debug is False


def test_debug_disabled_from_environment(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("NEXUS_DEBUG", "false")

    settings = Settings(_env_file=None)

    assert settings.debug is False


def test_constructor_overrides_environment(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("NEXUS_DEBUG", "true")

    settings = Settings(debug=False, _env_file=None)

    assert settings.debug is False


def test_settings_are_immutable() -> None:
    settings = Settings(debug=False, _env_file=None)

    with pytest.raises(ValidationError) as exc_info:
        settings.debug = True  # type: ignore[misc]

    assert exc_info.value.errors()[0]["type"] == "frozen_instance"
    assert settings.debug is False
