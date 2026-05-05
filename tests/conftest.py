import pytest
from fastapi.testclient import TestClient

from processor_service.routes.base import app


@pytest.fixture
def client():
    client = TestClient(app)
    return client
