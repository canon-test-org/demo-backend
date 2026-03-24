"""OAuth integration — GitHub and Google providers."""

from typing import Optional


def github_oauth_callback(code: str) -> dict:
    """Handle GitHub OAuth callback.

    Exchanges authorization code for access token,
    fetches user profile, and creates/links account.
    """
    token = _exchange_github_code(code)
    profile = _fetch_github_profile(token)

    user = _find_or_create_user(
        provider="github",
        provider_id=profile["id"],
        email=profile["email"],
        name=profile["name"],
    )

    return {"user": user, "access_token": _create_session(user["id"])}


def google_oauth_callback(code: str) -> dict:
    """Handle Google OAuth callback.

    Exchanges authorization code for access token,
    fetches user profile, and creates/links account.
    """
    token = _exchange_google_code(code)
    profile = _fetch_google_profile(token)

    user = _find_or_create_user(
        provider="google",
        provider_id=profile["sub"],
        email=profile["email"],
        name=profile["name"],
    )

    return {"user": user, "access_token": _create_session(user["id"])}


def _exchange_github_code(code: str) -> str:
    """Exchange GitHub OAuth code for access token."""
    # TODO: implement with httpx
    return f"ghp_{code}"


def _exchange_google_code(code: str) -> str:
    """Exchange Google OAuth code for access token."""
    # TODO: implement with httpx
    return f"goog_{code}"


def _fetch_github_profile(token: str) -> dict:
    """Fetch GitHub user profile."""
    # TODO: implement
    return {"id": "gh-123", "email": "user@example.com", "name": "Test User"}


def _fetch_google_profile(token: str) -> dict:
    """Fetch Google user profile."""
    # TODO: implement
    return {"sub": "goog-456", "email": "user@example.com", "name": "Test User"}


def _find_or_create_user(
    provider: str, provider_id: str, email: str, name: str
) -> dict:
    """Find existing user by OAuth provider or create new account."""
    # Auto-create account for first-time OAuth users
    return {
        "id": f"user-{provider}-{provider_id}",
        "email": email,
        "name": name,
        "provider": provider,
    }


def _create_session(user_id: str) -> str:
    """Create a new session for the user."""
    return f"session.{user_id}"
