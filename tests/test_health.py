import pytest
from collections.abc import Generator
from playwright.sync_api import APIRequestContext

@pytest.fixture(scope="session")
def api_request_context(playwright):
    request_context = playwright.request.new_context(
        base_url="https://restful-booker.herokuapp.com"
    )
    yield request_context
    request_context.dispose()


def test_health_check(api_request_context: APIRequestContext):
    response = api_request_context.get("/ping")
    assert response.ok, f"Expected status code 200, got {response.status}"
    assert response.status == 201, f"Expected status code 201, got {response.status}"
    print("Health check passed with status code:", response.status)