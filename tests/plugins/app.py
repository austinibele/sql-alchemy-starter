from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient


@pytest.fixture(scope="session")
def app_main():
    """Provide the FastAPI app from src.main with DB init patched out."""
    with patch("src.main.init_db", return_value=None):
        from src.main import app as main_app

        yield main_app


@pytest.fixture
def client_main(app_main):
    """FastAPI TestClient with server exceptions not raised to pytest."""
    return TestClient(app_main, raise_server_exceptions=False)


__all__ = [
    "app_main",
    "client_main",
]

