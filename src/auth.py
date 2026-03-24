"""Authentication module — session management and JWT handling."""

from datetime import datetime, timedelta
from typing import Optional

# JWT token configuration
ACCESS_TOKEN_EXPIRY = timedelta(minutes=15)
REFRESH_TOKEN_EXPIRY = timedelta(days=7)


def login(email: str, password: str) -> dict:
    """Authenticate user with email and password.

    Returns JWT access token and refresh token on success.
    Returns 401 error dict on failure.
    """
    user = _find_user_by_email(email)
    if not user or not _verify_password(password, user["password_hash"]):
        return {"error": "Invalid credentials", "status": 401}

    access_token = _create_jwt(user["id"], ACCESS_TOKEN_EXPIRY)
    refresh_token = _create_refresh_token(user["id"], REFRESH_TOKEN_EXPIRY)

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer",
        "expires_in": int(ACCESS_TOKEN_EXPIRY.total_seconds()),
    }


def _create_jwt(user_id: str, expiry: timedelta) -> str:
    """Create a signed JWT token."""
    # TODO: implement actual JWT signing
    return f"jwt.{user_id}.{datetime.utcnow().isoformat()}"


def _create_refresh_token(user_id: str, expiry: timedelta) -> str:
    """Create and store a refresh token."""
    # TODO: implement server-side storage
    return f"refresh.{user_id}.{datetime.utcnow().isoformat()}"


def _find_user_by_email(email: str) -> Optional[dict]:
    """Look up user by email address."""
    # TODO: implement database lookup
    return None


def _verify_password(password: str, password_hash: str) -> bool:
    """Verify password against stored hash."""
    # TODO: implement bcrypt verification
    return False
