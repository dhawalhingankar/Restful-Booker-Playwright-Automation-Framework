"""
Base API Client - Service Layer Pattern
======================================
Central reusable class for ALL API interactions.
Handles headers, auth (token/cookie), logging, error handling, timeouts.
"""

from playwright.sync_api import APIRequestContext, Playwright, APIResponse
from loguru import logger
from typing import Optional, Dict, Any, Union
import json
from config.config import BASE_URL, TIMEOUT, DEFAULT_HEADERS


class BaseClient:
    def __init__(self, playwright: Playwright, base_url: str = None):
        self.playwright = playwright
        self.base_url = base_url or BASE_URL
        self._request_context: Optional[APIRequestContext] = None
        self._auth_token: Optional[str] = None
        
        logger.add(
            "logs/api_tests.log",
            rotation="10 MB",
            retention="7 days",
            level="DEBUG",
            format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}"
        )
        logger.info(f"BaseClient initialized for: {self.base_url}")

    @property
    def request_context(self) -> APIRequestContext:
        if self._request_context is None:
            self._request_context = self.playwright.request.new_context(
                base_url=self.base_url,
                extra_http_headers=DEFAULT_HEADERS,
                timeout=TIMEOUT
            )
        return self._request_context

    def set_auth_token(self, token: str):
        """Set token (used as Cookie for Restful Booker)"""
        self._auth_token = token
        logger.info(f"Auth token set: {token[:8]}...")

    def _get_headers(self, extra_headers: Optional[Dict] = None) -> Dict:
        headers = DEFAULT_HEADERS.copy()
        if self._auth_token:
            headers["Cookie"] = f"token={self._auth_token}"
        if extra_headers:
            headers.update(extra_headers)
        return headers

    def _log_request(self, method: str, endpoint: str, payload: Any = None):
        logger.debug(f"→ {method} {endpoint}")
        if payload:
            logger.debug(f"   Payload: {json.dumps(payload, indent=2) if isinstance(payload, (dict, list)) else payload}")

    def _log_response(self, response: APIResponse, endpoint: str):
        status = response.status
        ok = "✅" if response.ok else "❌"
        logger.debug(f"← {ok} {status} {endpoint}")
        try:
            body = response.json()
            logger.debug(f"   Response: {json.dumps(body, indent=2)[:500]}...")
        except:
            logger.debug(f"   Response (text): {response.text()[:200]}...")

    def request(self,method: str,endpoint: str,data: Optional[Union[Dict, str]] = None,params: Optional[Dict] = None,headers: Optional[Dict] = None,**kwargs) -> APIResponse:
        full_headers = self._get_headers(headers)
        self._log_request(method.upper(), endpoint, data)

        response = self.request_context.fetch(
            endpoint,
            method=method.upper(),
            data=data,
            params=params,
            headers=full_headers,
            **kwargs
        )
        self._log_response(response, endpoint)
        return response

    # Convenience methods
    def get(self, endpoint: str, params: Optional[Dict] = None, headers: Optional[Dict] = None) -> APIResponse:
        return self.request("GET", endpoint, params=params, headers=headers)

    def post(self, endpoint: str, data: Optional[Dict] = None, headers: Optional[Dict] = None) -> APIResponse:
        return self.request("POST", endpoint, data=data, headers=headers)

    def put(self, endpoint: str, data: Optional[Dict] = None, headers: Optional[Dict] = None) -> APIResponse:
        return self.request("PUT", endpoint, data=data, headers=headers)

    def patch(self, endpoint: str, data: Optional[Dict] = None, headers: Optional[Dict] = None) -> APIResponse:
        return self.request("PATCH", endpoint, data=data, headers=headers)

    def delete(self, endpoint: str, headers: Optional[Dict] = None) -> APIResponse:
        return self.request("DELETE", endpoint, headers=headers)

    def dispose(self):
        if self._request_context:
            self._request_context.dispose()
            logger.info("Request context disposed")

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.dispose()
        return False

    def assert_status(self, response: APIResponse, expected: int):
        assert response.status == expected, (
            f"Expected status {expected}, got {response.status}\n"
            f"Response: {response.text()}"
        )