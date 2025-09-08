from unittest.mock import MagicMock

import pytest

from src.repo.example_repo import ExampleOrmRepo


@pytest.fixture
def mock_example_repo_main():
    return MagicMock(spec=ExampleOrmRepo)

__all__ = [
    "mock_example_repo_main",
]

