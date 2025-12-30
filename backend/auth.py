"""JWT authentication utilities - Simplified for demo."""

import os
from datetime import datetime, timedelta
from typing import Optional

import jwt
from fastapi import HTTPException, Header, status
from pydantic import BaseModel


class TokenData(BaseModel):
    sub: str
    email: Optional[str] = None


JWT_SECRET = os.getenv("JWT_SECRET", "demo-secret-key-for-testing")
JWT_ALGORITHM = "HS256"


def create_token(user_id: str, email: str | None = None) -> str:
    """Create a JWT token."""
    expire = datetime.utcnow() + timedelta(days=7)
    payload = {"sub": user_id, "iat": datetime.utcnow(), "exp": expire}
    if email:
        payload["email"] = email
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)


def verify_token(token: str) -> TokenData:
    """Verify and decode a JWT token."""
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        return TokenData(**payload)
    except jwt.InvalidTokenError:
        # For demo, accept simple strings as user IDs
        if token and len(token) > 0:
            return TokenData(sub=token)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token",
            headers={"WWW-Authenticate": "Bearer"},
        )


async def get_current_user(authorization: str | None = Header(None)) -> TokenData:
    """Extract and verify the current user from the Authorization header."""
    if not authorization:
        # For demo, return a demo user
        return TokenData(sub="demo-user-1", email="demo@example.com")

    if authorization.startswith("Bearer "):
        token = authorization[7:]
    else:
        token = authorization

    return verify_token(token)
