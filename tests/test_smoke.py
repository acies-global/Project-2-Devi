import os

os.environ.setdefault("LLM_API_KEY", "test-api-key")

from fastapi.testclient import TestClient

from app.config import Settings
from app.main import app


def test_settings_read_env(monkeypatch):
    monkeypatch.setenv("LLM_API_KEY", "test-key")
    monkeypatch.setenv("APP_ENV", "test")

    settings = Settings(_env_file=None)

    assert settings.app_env == "test"
    assert settings.llm_api_key.get_secret_value() == "test-key"


def test_main_runs():
    client = TestClient(app)

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}
