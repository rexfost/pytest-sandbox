import pytest

from sandbox.settings import DEFAULT_URL, api_url, debug_enabled


def test_api_url_default(monkeypatch):
    monkeypatch.delenv("SANDBOX_API_URL", raising=False)
    assert api_url() == DEFAULT_URL


def test_api_url_from_env(monkeypatch):
    monkeypatch.setenv("SANDBOX_API_URL", "http://localhost:8000")
    assert api_url() == "http://localhost:8000"


@pytest.mark.parametrize("value", ["1", "true", "TRUE", "yes"])
def test_debug_enabled(monkeypatch, value):
    monkeypatch.setenv("SANDBOX_DEBUG", value)
    assert debug_enabled() is True


def test_debug_disabled(monkeypatch):
    monkeypatch.delenv("SANDBOX_DEBUG", raising=False)
    assert debug_enabled() is False