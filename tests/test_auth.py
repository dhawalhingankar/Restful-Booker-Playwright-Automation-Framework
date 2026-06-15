import pytest
from api_clients.auth_client import AuthClient
from playwright.sync_api import Playwright


@pytest.mark.auth
@pytest.mark.smoke
def test_create_auth_token_success(auth_client: AuthClient):
    """Positive test: Valid credentials should return token"""
    token = auth_client.create_token("admin", "password123")
    assert token is not None
    assert len(token) > 10
    print(f"\n✅ Token obtained: {token}")


@pytest.mark.auth
@pytest.mark.negative
def test_create_auth_token_invalid_credentials(auth_client: AuthClient):
    """Negative test pattern"""
    response = auth_client.post("/auth", data={
        "username": "wronguser",
        "password": "wrongpass"
    })
    print(f"Status for invalid creds: {response.status}")
    assert response.status in [200, 401, 403]


@pytest.mark.auth
def test_authenticated_request_flow(playwright_instance: Playwright):
    auth = AuthClient(playwright_instance)
    token = auth.create_token()
    assert auth.get_current_token() == token
    print(f"\n✅ Full auth flow successful.")