"""
Social interaction API endpoints (likes, comments, remixes)
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import desc
from pydantic import BaseModel
from typing import List

from app.core.database import get_db
from app.models.video import Video
from app.models.like import Like
from app.models.comment import Comment
from app.models.user import User
from app.utils.auth import get_current_user_id

router = APIRouter(prefix="/api", tags=["social"])


# ==================== LIKES ====================

@router.post("/like/{video_id}")
async def like_video(
    video_id: int,
    db: Session = Depends(get_db),
    user_id: str = Depends(get_current_user_id)
):
    """
    Like a video

    Args:
        video_id: Video ID to like
        db: Database session
        user_id: Authenticated user ID

    Returns:
        Success message
    """
    # Get user
    user = db.query(User).filter(User.auth_provider_id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Check if video exists
    video = db.query(Video).filter(Video.id == video_id).first()
    if not video:
        raise HTTPException(status_code=404, detail="Video not found")

    # Check if already liked
    existing_like = db.query(Like).filter(
        Like.user_id == user.id,
        Like.video_id == video_id
    ).first()

    if existing_like:
        raise HTTPException(status_code=400, detail="Video already liked")

    # Create like
    like = Like(user_id=user.id, video_id=video_id)
    db.add(like)

    # Update video like count
    video.likes_count += 1

    db.commit()

    return {"message": "Video liked successfully", "likes_count": video.likes_count}


@router.delete("/like/{video_id}")
async def unlike_video(
    video_id: int,
    db: Session = Depends(get_db),
    user_id: str = Depends(get_current_user_id)
):
    """
    Unlike a video

    Args:
        video_id: Video ID to unlike
        db: Database session
        user_id: Authenticated user ID

    Returns:
        Success message
    """
    # Get user
    user = db.query(User).filter(User.auth_provider_id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Find like
    like = db.query(Like).filter(
        Like.user_id == user.id,
        Like.video_id == video_id
    ).first()

    if not like:
        raise HTTPException(status_code=404, detail="Like not found")

    # Get video
    video = db.query(Video).filter(Video.id == video_id).first()

    # Delete like
    db.delete(like)

    # Update video like count
    if video:
        video.likes_count = max(0, video.likes_count - 1)

    db.commit()

    return {"message": "Video unliked successfully", "likes_count": video.likes_count if video else 0}


# ==================== COMMENTS ====================

class CommentCreateRequest(BaseModel):
    text: str
    parent_id: int | None = None


@router.post("/comment/{video_id}")
async def add_comment(
    video_id: int,
    request: CommentCreateRequest,
    db: Session = Depends(get_db),
    user_id: str = Depends(get_current_user_id)
):
    """
    Add a comment to a video

    Args:
        video_id: Video ID
        request: Comment text and optional parent ID
        db: Database session
        user_id: Authenticated user ID

    Returns:
        Created comment
    """
    # Validate comment
    if len(request.text.strip()) < 1:
        raise HTTPException(status_code=400, detail="Comment cannot be empty")

    if len(request.text) > 500:
        raise HTTPException(status_code=400, detail="Comment too long (max 500 characters)")

    # Get user
    user = db.query(User).filter(User.auth_provider_id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Check if video exists
    video = db.query(Video).filter(Video.id == video_id).first()
    if not video:
        raise HTTPException(status_code=404, detail="Video not found")

    # Create comment
    comment = Comment(
        user_id=user.id,
        video_id=video_id,
        text=request.text.strip(),
        parent_id=request.parent_id
    )
    db.add(comment)

    # Update video comment count
    video.comments_count += 1

    db.commit()
    db.refresh(comment)

    return comment.to_dict(include_user=True)


@router.get("/comments/{video_id}")
async def get_comments(
    video_id: int,
    db: Session = Depends(get_db)
):
    """
    Get all comments for a video

    Args:
        video_id: Video ID
        db: Database session

    Returns:
        List of comments
    """
    comments = db.query(Comment).filter(
        Comment.video_id == video_id
    ).order_by(desc(Comment.created_at)).all()

    return [comment.to_dict(include_user=True) for comment in comments]


@router.delete("/comment/{comment_id}")
async def delete_comment(
    comment_id: int,
    db: Session = Depends(get_db),
    user_id: str = Depends(get_current_user_id)
):
    """
    Delete a comment (only by comment author)

    Args:
        comment_id: Comment ID
        db: Database session
        user_id: Authenticated user ID

    Returns:
        Success message
    """
    # Get user
    user = db.query(User).filter(User.auth_provider_id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Find comment
    comment = db.query(Comment).filter(Comment.id == comment_id).first()
    if not comment:
        raise HTTPException(status_code=404, detail="Comment not found")

    # Check ownership
    if comment.user_id != user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this comment")

    # Get video to update count
    video = db.query(Video).filter(Video.id == comment.video_id).first()

    # Delete comment
    db.delete(comment)

    # Update video comment count
    if video:
        video.comments_count = max(0, video.comments_count - 1)

    db.commit()

    return {"message": "Comment deleted successfully"}


# ==================== REMIX ====================

@router.post("/remix/{video_id}")
async def remix_video(
    video_id: int,
    db: Session = Depends(get_db),
    user_id: str = Depends(get_current_user_id)
):
    """
    Remix a video (duplicate prompt and style for new generation)

    Args:
        video_id: Source video ID
        db: Database session
        user_id: Authenticated user ID

    Returns:
        Source video details for regeneration
    """
    # Get source video
    source_video = db.query(Video).filter(Video.id == video_id).first()
    if not source_video:
        raise HTTPException(status_code=404, detail="Video not found")

    # Increment remix count
    source_video.remixes_count += 1
    db.commit()

    # Return prompt and style for client to regenerate
    return {
        "source_video_id": video_id,
        "prompt": source_video.prompt,
        "style": source_video.style,
        "message": "Ready to remix! Use the /api/generate endpoint with these details."
    }
