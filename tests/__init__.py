"""Tests package"""
import pytest
from app.config import get_settings


@pytest.fixture
def settings():
    """Get application settings for tests"""
    return get_settings()


@pytest.fixture
def mock_azure_credential(mocker):
    """Mock Azure credential for testing"""
    mock_cred = mocker.Mock()
    return mock_cred
