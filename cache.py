import os
import redis
import hashlib
import json

# Try to connect to Redis, fallback to in-memory dictionary if not available
REDIS_HOST = os.getenv("REDIS_HOST", "redis")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))

try:
    cache_client = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, db=0, decode_responses=True)
    cache_client.ping()
    USE_REDIS = True
except (redis.ConnectionError, redis.TimeoutError):
    USE_REDIS = False
    _fallback_cache = {}

def _generate_key(prefix: str, text: str) -> str:
    """Generate a consistent hash key for the text."""
    text_hash = hashlib.md5(text.encode("utf-8")).hexdigest()
    return f"{prefix}:{text_hash}"

def get_cached_commentary(text: str):
    key = _generate_key("commentary", text)
    if USE_REDIS:
        val = cache_client.get(key)
        return json.loads(val) if val else None
    else:
        return _fallback_cache.get(key)

def set_cached_commentary(text: str, commentary: str, audio_url: str):
    key = _generate_key("commentary", text)
    data = {"commentary": commentary, "audio_url": audio_url}
    if USE_REDIS:
        cache_client.setex(key, 3600, json.dumps(data)) # Cache for 1 hour
    else:
        _fallback_cache[key] = data

def record_cache_hit():
    """Helper for metrics to record a hit"""
    pass
