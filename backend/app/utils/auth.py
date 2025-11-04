"""
Authentication utilities for Clerk and Supabase
"""
from fastapi import HTTPException, Security
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Optional
import jwt
from app.core.config import get_settings
from app.models.user import User
from sqlalchemy.orm import Session

settings = get_settings()
security = HTTPBearer()


class AuthProvider:
    """Abstract auth provider interface"""

    def verify_token(self, token: str) -> dict:
        """Verify JWT token and return user data"""
        raise NotImplementedError


class ClerkAuth(AuthProvider):
    """Clerk authentication provider"""

    def verify_token(self, token: str) -> dict:
        """
        Verify Clerk JWT token

        Args:
            token: JWT token from Authorization header

        Returns:
            Dict with user_id and email
        """
        # TODO: Implement Clerk JWT verification
        # For now, return mock data for development
        if settings.DEBUG:
            return {
                "user_id": "clerk_user_123",
                "email": "user@example.com",
                "username": "testuser"
            }

        # Real implementation would use Clerk's SDK
        # from clerk_backend_api import Clerk
        # clerk = Clerk(bearer_auth=settings.CLERK_SECRET_KEY)
        # verified = clerk.verify_token(token)
        raise NotImplementedError("Clerk authentication not yet implemented")


class SupabaseAuth(AuthProvider):
    """Supabase authentication provider"""

    def verify_token(self, token: str) -> dict:
        """
        Verify Supabase JWT token

        Args:
            token: JWT token from Authorization header

        Returns:
            Dict with user_id and email
        """
        # TODO: Implement Supabase JWT verification
        # For now, return mock data for development
        if settings.DEBUG:
            return {
                "user_id": "supabase_user_123",
                "email": "user@example.com",
                "username": "testuser"
            }

        # Real implementation would verify Supabase JWT
        raise NotImplementedError("Supabase authentication not yet implemented")


def get_auth_provider() -> AuthProvider:
    """Get configured auth provider"""
    if settings.AUTH_PROVIDER.lower() == "clerk":
        return ClerkAuth()
    elif settings.AUTH_PROVIDER.lower() == "supabase":
        return SupabaseAuth()
    else:
        raise ValueError(f"Unknown auth provider: {settings.AUTH_PROVIDER}")


def get_current_user_id(
    credentials: HTTPAuthorizationCredentials = Security(security)
) -> str:
    """
    Dependency to get current authenticated user ID

    Usage:
        @app.get("/protected")
        def protected_route(user_id: str = Depends(get_current_user_id)):
            ...
    """
    try:
        token = credentials.credentials
        auth_provider = get_auth_provider()
        user_data = auth_provider.verify_token(token)
        return user_data["user_id"]
    except Exception as e:
        raise HTTPException(status_code=401, detail=f"Invalid authentication: {str(e)}")


def get_or_create_user(db: Session, user_data: dict) -> User:
    """
    Get existing user or create new one from auth provider data

    Args:
        db: Database session
        user_data: User data from auth provider

    Returns:
        User model instance
    """
    user = db.query(User).filter(User.auth_provider_id == user_data["user_id"]).first()

    if not user:
        user = User(
            auth_provider_id=user_data["user_id"],
            email=user_data.get("email"),
            username=user_data.get("username", user_data.get("email", "").split("@")[0]),
            full_name=user_data.get("name")
        )
        db.add(user)
        db.commit()
        db.refresh(user)

    return user


async def verify_content(text: str) -> dict:
    """
    Verify content using OpenAI Moderation API

    Args:
        text: Content to verify (prompt, comment, etc.)

    Returns:
        Dict with: is_safe (bool), categories (list), scores (dict)
    """
    if not settings.ENABLE_CONTENT_FILTERING:
        return {"is_safe": True, "categories": [], "scores": {}}

    # TODO: Implement OpenAI Moderation API
    # For now, basic keyword filtering
    banned_keywords = ["nsfw", "violence", "hate", "illegal"]
    text_lower = text.lower()

    flagged_categories = [kw for kw in banned_keywords if kw in text_lower]

    return {
        "is_safe": len(flagged_categories) == 0,
        "categories": flagged_categories,
        "scores": {}
    }
