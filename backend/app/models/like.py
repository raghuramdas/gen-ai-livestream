"""
Like model for video engagement
"""
from sqlalchemy import Column, Integer, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base


class Like(Base):
    __tablename__ = "likes"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    video_id = Column(Integer, ForeignKey("videos.id"), nullable=False)

    # Timestamp
    created_at = Column(DateTime, default=datetime.utcnow, index=True)

    # Relationships
    user = relationship("User", back_populates="likes")
    video = relationship("Video", back_populates="likes")

    # Ensure a user can only like a video once
    __table_args__ = (
        UniqueConstraint("user_id", "video_id", name="unique_user_video_like"),
    )

    def __repr__(self):
        return f"<Like(id={self.id}, user_id={self.user_id}, video_id={self.video_id})>"

    def to_dict(self):
        """Convert like to dictionary"""
        return {
            "id": self.id,
            "user_id": self.user_id,
            "video_id": self.video_id,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }
