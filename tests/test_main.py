"""Unit tests for the core application module."""

import pytest

from app.main import AppConfig, get_health_report


@pytest.mark.unit
def test_get_health_report_returns_ok_status() -> None:
    # Arrange
    config = AppConfig(app_env="ci", log_level="WARNING")

    # Act
    report = get_health_report(config)

    # Assert
    assert report.status == "ok"
    assert report.environment == "ci"
