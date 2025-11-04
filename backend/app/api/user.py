"""
User management API endpoints
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional

from app.core.database import get_db
from app.models.user import User
from app.utils.auth import get_current_user_id

router = APIRouter(prefix="/api/user", tags=["user"])


class UserUpdateRequest(BaseModel):
    full_name: Optional[str] = None
    bio: Optional[str] = None
    avatar_url: Optional[str] = None


@router.get("/me")
async def get_current_user(
    db: Session = Depends(get_db),
    user_id: str = Depends(get_current_user_id)
):
    """
    Get current authenticated user profile

    Args:
        db: Database session
        user_id: Authenticated user ID

    Returns:
        User profile data
    """
    user = db.query(User).filter(User.auth_provider_id == user_id).first()

    if not user:
        # Create user if doesn't exist (first login)
        user = User(
            auth_provider_id=user_id,
            email=f"{user_id}@example.com",  # Should be replaced with real email from auth
            username=f"user_{user_id[:8]}"
        )
        db.add(user)
        db.commit()
        db.refresh(user)

    return user.to_dict()


@router.put("/me")
async def update_current_user(
    request: UserUpdateRequest,
    db: Session = Depends(get_db),
    user_id: str = Depends(get_current_user_id)
):
    """
    Update current user profile

    Args:
        request: Update request with optional fields
        db: Database session
        user_id: Authenticated user ID

    Returns:
        Updated user profile
    """
    user = db.query(User).filter(User.auth_provider_id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Update fields
    if request.full_name is not None:
        user.full_name = request.full_name

    if request.bio is not None:
        if len(request.bio) > 500:
            raise HTTPException(status_code=400, detail="Bio too long (max 500 characters)")
        user.bio = request.bio

    if request.avatar_url is not None:
        user.avatar_url = request.avatar_url

    db.commit()
    db.refresh(user)

    return user.to_dict()


@router.get("/{username}")
async def get_user_profile(
    username: str,
    db: Session = Depends(get_db)
):
    """
    Get public user profile by username

    Args:
        username: User's username
        db: Database session

    Returns:
        User profile data
    """
    user = db.query(User).filter(User.username == username).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return user.to_dict()


@router.get("/{username}/stats")
async def get_user_stats(
    username: str,
    db: Session = Depends(get_db)
):
    """
    Get detailed user statistics

    Args:
        username: User's username
        db: Database session

    Returns:
        User stats including total views, likes, etc.
    """
    from sqlalchemy import func
    from app.models.video import Video

    user = db.query(User).filter(User.username == username).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Aggregate stats from user's videos
    stats = db.query(
        func.sum(Video.views_count).label("total_views"),
        func.sum(Video.likes_count).label("total_likes"),
        func.sum(Video.comments_count).label("total_comments"),
        func.sum(Video.remixes_count).label("total_remixes")
    ).filter(Video.creator_id == user.id).first()

    return {
        "user": user.to_dict(),
        "stats": {
            "total_videos": user.videos_count,
            "total_views": stats.total_views or 0,
            "total_likes": stats.total_likes or 0,
            "total_comments": stats.total_comments or 0,
            "total_remixes": stats.total_remixes or 0,
            "followers": user.followers_count,
            "following": user.following_count
        }
    }
