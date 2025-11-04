"""
Feed API endpoints for video discovery
"""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import desc
from typing import List, Optional

from app.core.database import get_db
from app.models.video import Video
from app.models.user import User
from app.utils.auth import get_current_user_id

router = APIRouter(prefix="/api/feed", tags=["feed"])


@router.get("")
async def get_feed(
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    sort_by: str = Query("recent", regex="^(recent|trending|popular)$"),
    db: Session = Depends(get_db),
    user_id: Optional[str] = None  # Optional for public feed
):
    """
    Get paginated video feed

    Args:
        page: Page number (starts at 1)
        limit: Videos per page (max 100)
        sort_by: Sort order - "recent", "trending", or "popular"
        db: Database session
        user_id: Optional authenticated user ID

    Returns:
        List of videos with pagination metadata
    """
    offset = (page - 1) * limit

    # Base query - only approved videos
    query = db.query(Video).filter(Video.is_approved == True)

    # Sort by criteria
    if sort_by == "recent":
        query = query.order_by(desc(Video.created_at))
    elif sort_by == "trending":
        # Simple trending: recent videos with high engagement
        # Could be improved with a time-weighted score
        query = query.order_by(
            desc(Video.likes_count + Video.comments_count * 2 + Video.remixes_count * 3)
        )
    elif sort_by == "popular":
        query = query.order_by(desc(Video.likes_count))

    # Get total count
    total = query.count()

    # Get paginated results
    videos = query.offset(offset).limit(limit).all()

    # Format response
    videos_data = [video.to_dict(include_creator=True) for video in videos]

    return {
        "videos": videos_data,
        "pagination": {
            "page": page,
            "limit": limit,
            "total": total,
            "pages": (total + limit - 1) // limit,
            "has_next": offset + limit < total,
            "has_prev": page > 1
        }
    }


@router.get("/{video_id}")
async def get_video(
    video_id: int,
    db: Session = Depends(get_db)
):
    """
    Get a single video by ID

    Args:
        video_id: Video ID
        db: Database session

    Returns:
        Video details
    """
    video = db.query(Video).filter(Video.id == video_id).first()

    if not video:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="Video not found")

    # Increment view count
    video.views_count += 1
    db.commit()

    return video.to_dict(include_creator=True)


@router.get("/user/{username}")
async def get_user_videos(
    username: str,
    page: int = Query(1, ge=1),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """
    Get all videos by a specific user

    Args:
        username: User's username
        page: Page number
        limit: Videos per page
        db: Database session

    Returns:
        List of user's videos
    """
    # Find user
    user = db.query(User).filter(User.username == username).first()
    if not user:
        from fastapi import HTTPException
        raise HTTPException(status_code=404, detail="User not found")

    offset = (page - 1) * limit

    # Get user's videos
    query = db.query(Video).filter(
        Video.creator_id == user.id,
        Video.is_approved == True
    ).order_by(desc(Video.created_at))

    total = query.count()
    videos = query.offset(offset).limit(limit).all()

    videos_data = [video.to_dict(include_creator=False) for video in videos]

    return {
        "user": user.to_dict(),
        "videos": videos_data,
        "pagination": {
            "page": page,
            "limit": limit,
            "total": total,
            "pages": (total + limit - 1) // limit,
            "has_next": offset + limit < total,
            "has_prev": page > 1
        }
    }
