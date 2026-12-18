import pytest

from case_management import config


def test_missing_key(monkeypatch):
    monkeypatch.setattr(config, "load_dotenv", lambda: None)
    monkeypatch.delenv("DEEPSEEK_API_KEY", raising=False)
    with pytest.raises(RuntimeError, match="DEEPSEEK_API_KEY"):
        config.create_client()


def test_config_overrides(monkeypatch):
    monkeypatch.setattr(config, "load_dotenv", lambda: None)
    monkeypatch.setattr(config, "OpenAI", lambda **kwargs: kwargs)
    monkeypatch.setenv("DEEPSEEK_API_KEY", "offline")
    monkeypatch.setenv("DEEPSEEK_BASE_URL", "https://example.invalid")
    monkeypatch.setenv("DEEPSEEK_MODEL", "offline-model")
    assert config.create_client()["base_url"] == "https://example.invalid"
    assert config.get_model() == "offline-model"


def test_data_path_is_absolute():
    assert config.CASES_FILE.is_absolute()
    assert config.CASES_FILE.name == "cases.json"
