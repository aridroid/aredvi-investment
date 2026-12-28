from aredvi.config import get_environment
import pytest
import logging


def test_get_environment_defaults_to_development(monkeypatch):
    monkeypatch.delenv("AREDVI_ENV", raising=False)

    assert get_environment() == "development"


def test_get_environment_returns_configured_value(monkeypatch):
    monkeypatch.setenv("AREDVI_ENV", "production")

    assert get_environment() == "production"
    
def test_get_environment_rejects_invalid_value(monkeypatch):
    monkeypatch.setenv("AREDVI_ENV", "prodution")
    with pytest.raises(ValueError, match="Invalid environment"):
        get_environment()   
        
def test_invalid_environment_is_logged(monkeypatch, caplog):
    monkeypatch.setenv("AREDVI_ENV", "prodution")
    with caplog.at_level(logging.ERROR, logger="aredvi.config"):
        with pytest.raises(ValueError, match="Invalid environment"):
            get_environment()
    assert "Invalid environment: prodution" in caplog.text         