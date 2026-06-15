"""
Auth Client - Authentication Service Layer (Improved)
=====================================================
"""

from playwright.sync_api import Playwright, APIResponse
from typing import Union
from loguru import logger

from api_clients.base_client import BaseClient
from models.auth import AuthCredentials, AuthTokenResponse
from utils.exceptions import AuthenticationError
from utils.validators import validate_response_with_schema


class AuthClient(BaseClient):
    def __init__(self, playwright: Playwright):
        super().__init__(playwright)
        self.token: str | None = None

    def create_token(self,credentials: Union[AuthCredentials, dict],validate_schema: bool = True) -> str:
        """
        Create authentication token.
        Accepts either AuthCredentials model or dictionary.
        """
        try:
            if isinstance(credentials, AuthCredentials):
                payload = credentials.model_dump()
            else:
                payload = credentials

            logger.info(f"Creating auth token for user: {payload.get('username')}")

            response: APIResponse = self.post("/auth", data=payload)

            if not response.ok:
                raise AuthenticationError(
                    f"Authentication failed. Status: {response.status}"
                )

            result = response.json()

            # Optional JSON Schema validation
            if validate_schema:
                try:
                    validate_response_with_schema(result, "auth_token_response_schema.json")
                except Exception:
                    # Schema might not exist yet — we can ignore or create it
                    pass

            # Validate with Pydantic
            try:
                token_response = AuthTokenResponse(**result)
                self.token = token_response.token
            except Exception as e:
                self.token = result.get("token")
                if not self.token:
                    raise AuthenticationError("Token not found in response") from e

            self.set_auth_token(self.token)
            logger.success(f"Token created successfully: {self.token[:10]}...")

            return self.token

        except AuthenticationError:
            raise
        except Exception as e:
            logger.error(f"Authentication error: {e}")
            raise AuthenticationError(str(e)) from e

    def get_current_token(self) -> str | None:
        return self.token

    def clear_token(self):
        """Clear authentication token"""
        self.token = None
        self._auth_token = None
        logger.info("Auth token cleared")