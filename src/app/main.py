"""Minimal typed application entrypoint and configuration boundary."""

from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class AppConfig(BaseSettings):
    """Runtime settings loaded from environment variables."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_env: str = Field(default="local", description="Deployment environment name")
    log_level: str = Field(default="INFO", description="Application log level")


class HealthReport(BaseModel, frozen=True):
    """Immutable health check response contract."""

    status: str
    environment: str


def get_health_report(config: AppConfig | None = None) -> HealthReport:
    """Return the service health report using the provided or default configuration."""
    resolved = config or AppConfig()
    return HealthReport(status="ok", environment=resolved.app_env)


def main() -> None:
    """Run entrypoint and print structured health status."""
    report = get_health_report()
    print(report.model_dump_json())


if __name__ == "__main__":
    main()
