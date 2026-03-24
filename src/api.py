"""API routes — RESTful endpoints for the demo backend."""


def health_check() -> dict:
    """GET /health — returns service status."""
    return {
        "data": {
            "status": "healthy",
            "version": "0.1.0",
        },
        "error": None,
        "meta": {"request_id": "stub"},
    }


def list_users(cursor: str = "", limit: int = 20) -> dict:
    """GET /users — list users with cursor pagination."""
    return {
        "data": [],
        "error": None,
        "meta": {
            "cursor": cursor,
            "limit": limit,
            "has_more": False,
        },
    }
