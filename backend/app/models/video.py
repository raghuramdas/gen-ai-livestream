"""
Video model for storing generated videos
"""
from sqlalchemy import Column, Integer, String, DateTime, Float, Boolean, ForeignKey, Text, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base


class Video(Base):
    __tablename__ = "videos"

    id = Column(Integer, primary_key=True, index=True)
    creator_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    # Video content
    prompt = Column(Text, nullable=False)
    style = Column(String, nullable=False)
    url = Column(String, nullable=False)  # S3 URL
    thumbnail_url = Column(String, nullable=True)

    # Generation metadata
    job_id = Column(String, unique=True, index=True)
    provider = Column(String, default="mock")  # "mock", "pika", "runway"
    generation_time = Column(Float, nullable=True)  # seconds
    cost = Column(Float, default=0.0)  # USD

    # Video properties
    duration = Column(Float, nullable=True)  # seconds
    resolution = Column(String, default="1080x1920")
    fps = Column(Integer, default=30)

    # Engagement stats
    views_count = Column(Integer, default=0)
    likes_count = Column(Integer, default=0)
    comments_count = Column(Integer, default=0)
    remixes_count = Column(Integer, default=0)

    # Moderation
    is_flagged = Column(Boolean, default=False)
    is_approved = Column(Boolean, default=True)
    moderation_notes = Column(Text, nullable=True)

    # Additional metadata
    metadata = Column(JSON, nullable=True)

    # Source (if remixed)
    source_video_id = Column(Integer, ForeignKey("videos.id"), nullable=True)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    creator = relationship("User", back_populates="videos")
    likes = relationship("Like", back_populates="video", cascade="all, delete-orphan")
    comments = relationship("Comment", back_populates="video", cascade="all, delete-orphan")
    remixes = relationship("Video", remote_side=[id], backref="source_video")

    def __repr__(self):
        return f"<Video(id={self.id}, creator_id={self.creator_id}, prompt='{self.prompt[:30]}...')>"

    def to_dict(self, include_creator=True):
        """Convert video to dictionary"""
        data = {
            "id": self.id,
            "prompt": self.prompt,
            "style": self.style,
            "url": self.url,
            "thumbnail_url": self.thumbnail_url,
            "duration": self.duration,
            "resolution": self.resolution,
            "views_count": self.views_count,
            "likes_count": self.likes_count,
            "comments_count": self.comments_count,
            "remixes_count": self.remixes_count,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }

        if include_creator and self.creator:
            data["creator"] = self.creator.to_dict()

        return data
