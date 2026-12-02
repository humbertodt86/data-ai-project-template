"""Contract and schema validation tests (extend for LLM/pipeline evals)."""

import json

import pytest

from app.main import HealthReport


@pytest.mark.contract
def test_health_report_serializes_to_expected_contract() -> None:
    # Arrange
    report = HealthReport(status="ok", environment="local")

    # Act
    payload = json.loads(report.model_dump_json())

    # Assert
    assert set(payload.keys()) == {"status", "environment"}
    assert payload["status"] == "ok"
