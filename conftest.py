
import pytest
from config.config import BASE_URL
from api_client import APIClient


@pytest.fixture(scope="session")
def api_client():
    client = APIClient(BASE_URL)
    yield client
    client.session.close()
