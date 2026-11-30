"""Configuration for the local TRACE-OM explanation interface."""

from pathlib import Path
from typing import Literal

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, EnvSettingsSource, SettingsConfigDict


def default_library() -> Path:
    current = Path.home() / ".trace-om" / "library"
    previous = Path.home() / ".exact-explain" / "library"
    return previous if previous.is_dir() and not current.exists() else current


class InspectSettings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="TRACE_INSPECT_", extra="ignore")

    package: Path | None = None
    frontend_dir: Path | None = None
    library_dir: Path = Field(default_factory=default_library)
    profile: Literal["local_app", "public_demo"] = "local_app"
    host: str = "127.0.0.1"
    port: int = Field(default=8000, ge=1, le=65535)
    log_level: Literal["critical", "error", "warning", "info", "debug"] = "info"

    @classmethod
    def settings_customise_sources(cls, settings_cls, init_settings, env_settings,
                                   dotenv_settings, file_secret_settings):
        previous = EnvSettingsSource(settings_cls, env_prefix="EXACT_INSPECT_")
        return init_settings, env_settings, previous, dotenv_settings, file_secret_settings

    @field_validator("package", "frontend_dir", "library_dir", mode="after")
    @classmethod
    def resolve_path(cls, value: Path | None) -> Path | None:
        return value.expanduser().resolve() if value is not None else None


Settings = InspectSettings
