"""
Redis utilities for caching and job queues
"""
import redis
import json
from typing import Optional, Any
from app.core.config import get_settings

settings = get_settings()


class RedisClient:
    """Redis client wrapper for caching and queuing"""

    def __init__(self):
        self.redis = redis.Redis(
            host=settings.REDIS_HOST,
            port=settings.REDIS_PORT,
            db=settings.REDIS_DB,
            decode_responses=True
        )

    def get(self, key: str) -> Optional[Any]:
        """Get a value from Redis"""
        try:
            value = self.redis.get(key)
            if value:
                return json.loads(value)
            return None
        except Exception as e:
            print(f"Redis GET error: {e}")
            return None

    def set(self, key: str, value: Any, expire: Optional[int] = None) -> bool:
        """
        Set a value in Redis

        Args:
            key: Cache key
            value: Value to cache (will be JSON serialized)
            expire: Expiration time in seconds (optional)

        Returns:
            True if successful
        """
        try:
            serialized = json.dumps(value)
            if expire:
                return self.redis.setex(key, expire, serialized)
            else:
                return self.redis.set(key, serialized)
        except Exception as e:
            print(f"Redis SET error: {e}")
            return False

    def delete(self, key: str) -> bool:
        """Delete a key from Redis"""
        try:
            return bool(self.redis.delete(key))
        except Exception as e:
            print(f"Redis DELETE error: {e}")
            return False

    def push_job(self, queue_name: str, job_data: dict) -> bool:
        """
        Push a job to a queue

        Args:
            queue_name: Name of the queue
            job_data: Job data dictionary

        Returns:
            True if successful
        """
        try:
            serialized = json.dumps(job_data)
            self.redis.rpush(queue_name, serialized)
            return True
        except Exception as e:
            print(f"Redis PUSH error: {e}")
            return False

    def pop_job(self, queue_name: str, timeout: int = 0) -> Optional[dict]:
        """
        Pop a job from a queue

        Args:
            queue_name: Name of the queue
            timeout: Block timeout in seconds (0 = non-blocking)

        Returns:
            Job data dictionary or None
        """
        try:
            if timeout > 0:
                result = self.redis.blpop(queue_name, timeout)
                if result:
                    _, job_data = result
                    return json.loads(job_data)
            else:
                job_data = self.redis.lpop(queue_name)
                if job_data:
                    return json.loads(job_data)
            return None
        except Exception as e:
            print(f"Redis POP error: {e}")
            return None

    def increment(self, key: str, amount: int = 1) -> int:
        """Increment a counter"""
        try:
            return self.redis.incrby(key, amount)
        except Exception as e:
            print(f"Redis INCREMENT error: {e}")
            return 0


# Singleton instance
_redis_client = None


def get_redis_client() -> RedisClient:
    """Get or create Redis client instance"""
    global _redis_client
    if _redis_client is None:
        _redis_client = RedisClient()
    return _redis_client
