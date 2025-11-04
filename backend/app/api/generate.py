"""
Video generation API endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
import time

from app.core.database import get_db
from app.core.video_generator import get_video_generator
from app.models.video import Video
from app.models.user import User
from app.utils.s3 import upload_to_s3
from app.utils.auth import get_current_user_id, get_or_create_user, verify_content

router = APIRouter(prefix="/api/generate", tags=["generate"])


class GenerateRequest(BaseModel):
    prompt: str
    style: str = "realistic"
    voice_input: Optional[str] = None


class GenerateResponse(BaseModel):
    id: int
    job_id: str
    status: str
    url: Optional[str] = None
    message: str


@router.post("", response_model=GenerateResponse)
async def generate_video(
    request: GenerateRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    user_id: str = Depends(get_current_user_id)
):
    """
    Generate a new video from a text prompt

    Args:
        request: Generation request with prompt and style
        db: Database session
        user_id: Authenticated user ID

    Returns:
        GenerateResponse with job status and video URL
    """
    # Validate prompt
    if len(request.prompt) < 3:
        raise HTTPException(status_code=400, detail="Prompt too short (minimum 3 characters)")

    if len(request.prompt) > 1000:
        raise HTTPException(status_code=400, detail="Prompt too long (maximum 1000 characters)")

    # Content moderation
    moderation_result = await verify_content(request.prompt)
    if not moderation_result["is_safe"]:
        raise HTTPException(
            status_code=400,
            detail=f"Content violates policy: {', '.join(moderation_result['categories'])}"
        )

    # Get or create user
    user = db.query(User).filter(User.auth_provider_id == user_id).first()
    if not user:
        user = User(
            auth_provider_id=user_id,
            email=f"{user_id}@example.com",  # Placeholder
            username=f"user_{user_id[:8]}"
        )
        db.add(user)
        db.commit()
        db.refresh(user)

    try:
        # Generate video
        start_time = time.time()
        generator = get_video_generator()

        video_data = generator.generate(
            prompt=request.prompt,
            style=request.style
        )

        generation_time = time.time() - start_time

        # Upload to S3
        video_url = upload_to_s3(video_data["file_path"])

        # Create video record
        video = Video(
            creator_id=user.id,
            prompt=request.prompt,
            style=request.style,
            url=video_url,
            job_id=video_data["job_id"],
            provider=video_data.get("metadata", {}).get("provider", "mock"),
            generation_time=generation_time,
            duration=video_data.get("duration"),
            resolution=video_data.get("metadata", {}).get("resolution", "1080x1920"),
            fps=video_data.get("metadata", {}).get("fps", 30),
            metadata=video_data.get("metadata")
        )

        db.add(video)

        # Update user stats
        user.videos_count += 1

        db.commit()
        db.refresh(video)

        return GenerateResponse(
            id=video.id,
            job_id=video.job_id,
            status="completed",
            url=video.url,
            message="Video generated successfully"
        )

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Generation failed: {str(e)}")


@router.get("/status/{job_id}")
async def get_generation_status(
    job_id: str,
    db: Session = Depends(get_db),
    user_id: str = Depends(get_current_user_id)
):
    """
    Check the status of a video generation job

    Args:
        job_id: Job ID from generation request
        db: Database session
        user_id: Authenticated user ID

    Returns:
        Job status and video details if complete
    """
    video = db.query(Video).filter(Video.job_id == job_id).first()

    if not video:
        # Check with video generator provider
        generator = get_video_generator()
        status_data = generator.check_status(job_id)
        return {
            "job_id": job_id,
            "status": status_data["status"],
            "progress": status_data.get("progress", 0)
        }

    return {
        "job_id": job_id,
        "status": "completed",
        "video": video.to_dict()
    }
