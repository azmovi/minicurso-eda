import pytest_asyncio
import pytest
from fastapi.testclient import TestClient
from faststream.rabbit import TestRabbitBroker

from src.app import app, rabbit_router


@pytest_asyncio.fixture
async def broker():
    async with TestRabbitBroker(rabbit_router.broker) as br:
        yield br


@pytest.fixture
def client(broker):
    with TestClient(app) as test_client:
        yield test_client
