"""
Comment model for video discussions
"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base


class Comment(Base):
    __tablename__ = "comments"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    video_id = Column(Integer, ForeignKey("videos.id"), nullable=False)

    # Content
    text = Column(Text, nullable=False)

    # Optional parent comment for threading
    parent_id = Column(Integer, ForeignKey("comments.id"), nullable=True)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="comments")
    video = relationship("Video", back_populates="comments")
    replies = relationship("Comment", remote_side=[id], backref="parent")

    def __repr__(self):
        return f"<Comment(id={self.id}, user_id={self.user_id}, video_id={self.video_id})>"

    def to_dict(self, include_user=True):
        """Convert comment to dictionary"""
        data = {
            "id": self.id,
            "video_id": self.video_id,
            "text": self.text,
            "parent_id": self.parent_id,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None
        }

        if include_user and self.user:
            data["user"] = self.user.to_dict()

        return data
