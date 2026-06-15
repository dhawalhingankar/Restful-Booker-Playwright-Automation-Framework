"""
Pytest Configuration & Shared Fixtures
"""

import pytest
from playwright.sync_api import sync_playwright, Playwright

from loguru import logger
from api_clients.base_client import BaseClient
from api_clients.auth_client import AuthClient
from api_clients.booking_client import BookingClient


@pytest.fixture(scope="session")
def playwright_instance():       # -> Playwright
    p = sync_playwright().start()
    logger.info("Starting Playwright session")
    yield p
    logger.info("Stopping Playwright session")
    p.stop()


@pytest.fixture(scope="function")
def api_client(playwright_instance: Playwright): #-> BaseClient
    client = BaseClient(playwright_instance)
    yield client
    client.dispose()


@pytest.fixture(scope="function")
def auth_client(playwright_instance: Playwright):   # -> AuthClient
    client = AuthClient(playwright_instance)
    yield client
    client.dispose()


@pytest.fixture(scope="function")
def auth_token(auth_client: AuthClient) -> str:
    token = auth_client.create_token()
    return token


@pytest.fixture(scope="function")
def authenticated_auth_client(auth_client: AuthClient, auth_token: str) -> AuthClient:
    """Use this only for authentication-related tests"""
    return auth_client


@pytest.fixture(scope="function")
def booking_client(playwright_instance: Playwright):   #  -> BookingClient
    """Dedicated BookingClient fixture (no auth by default)"""
    client = BookingClient(playwright_instance)
    yield client
    client.dispose()


@pytest.fixture(scope="function")
def authenticated_booking_client(playwright_instance: Playwright, auth_token: str):   # -> BookingClient
    """
    Returns a BookingClient with authentication token already set.
    Use this for tests that need to do authenticated booking operations (Update/Delete).
    """
    client = BookingClient(playwright_instance)
    client.set_auth_token(auth_token)      # ← Set the token so it can do PUT/DELETE
    yield client
    client.dispose()