"""
Pydantic Models for Authentication Domain
=========================================
"""

from pydantic import BaseModel, Field


class AuthCredentials(BaseModel):
    """Model for login credentials (used when calling /auth)"""
    username: str = Field(..., min_length=3, description="Username for authentication")
    password: str = Field(..., min_length=6, description="Password for authentication")


class AuthTokenResponse(BaseModel):
    """Response model when authentication is successful"""
    token: str = Field(..., min_length=10, description="Authentication token")