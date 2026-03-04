"""
Shared pytest fixtures available to all test modules.
"""

import pytest
from utils.api_client import APIClient


@pytest.fixture(scope="session")
def api():
    """Session-scoped API client — reuses one TCP connection for speed."""
    return APIClient()


@pytest.fixture
def sample_post():
    """Sample payload used by create / update tests."""
    return {
        "title": "Test Post Title",
        "body": "This is a test post body for validation.",
        "userId": 1,
    }
