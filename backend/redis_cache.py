import os
from typing import Optional

import redis


REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")


def get_redis_client() -> Optional[redis.Redis]:
    try:
        client = redis.from_url(REDIS_URL, decode_responses=True)
        # Trigger a real connection; if Redis is down this will raise
        client.ping()
        return client
    except Exception:
        # If Redis is not available, just disable caching
        return None

