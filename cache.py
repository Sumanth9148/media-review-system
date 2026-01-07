"""
Redis-based cache implementation.
Provides caching with Redis or falls back to in-memory storage.
"""

import json

class Cache:

    def __init__(self, host='localhost', port=6379, db=0):
        """
        Initialize Redis connection.
        Falls back to simple dict cache if Redis is not available.
        """
        self.use_redis = False
        self.redis_client = None
        self.fallback_cache = {}

        # Try to import and connect to Redis
        try:
            # Check if redis module is available
            import redis  # noqa: F401
            self.redis_client = redis.Redis(host=host, port=port, db=db, decode_responses=True)
            # Test connection
            self.redis_client.ping()
            self.use_redis = True
            # Connected successfully - silent operation
        except (ImportError, Exception) as e:
            # Redis not available or connection failed - silent fallback
            self.use_redis = False

    def _serialize(self, value):
        """Convert Python objects to JSON strings for Redis storage."""
        if isinstance(value, (str, int, float, bool)):
            return str(value)
        return json.dumps(value)

    def _deserialize(self, value):
        """Convert JSON strings back to Python objects."""
        if value is None:
            return None
        try:
            return json.loads(value)
        except (json.JSONDecodeError, TypeError):
            return value

    def get(self, key):
        """
        Get a value from cache by key.
        Returns None if key doesn't exist.
        """
        if self.use_redis:
            value = self.redis_client.get(key)
            return self._deserialize(value)
        else:
            return self.fallback_cache.get(key, None)

    def set(self, key, value, ex=None):
        """
        Store a key-value pair in cache.
        ex: expiration time in seconds (optional).
        """
        if self.use_redis:
            serialized_value = self._serialize(value)
            if ex:
                self.redis_client.setex(key, ex, serialized_value)
            else:
                self.redis_client.set(key, serialized_value)
        else:
            self.fallback_cache[key] = value

    def delete(self, key):
        """
        Remove a key from cache if it exists.
        """
        if self.use_redis:
            self.redis_client.delete(key)
        else:
            if key in self.fallback_cache:
                del self.fallback_cache[key]

    def get_media_reviews(self, media_id):
        """
        Get cached reviews for a specific media item.
        Returns None if not cached.
        """
        cache_key = f"media_reviews:{media_id}"
        return self.get(cache_key)

    def set_media_reviews(self, media_id, reviews, ex=3600):
        """
        Cache reviews for a media item.
        Expires after 1 hour by default.
        """
        cache_key = f"media_reviews:{media_id}"
        self.set(cache_key, reviews, ex=ex)

    def get_top_rated(self):
        """
        Get cached top-rated media list.
        """
        return self.get("top_rated")

    def set_top_rated(self, top_rated, ex=1800):
        """
        Cache the top-rated media list.
        Expires after 30 minutes by default.
        """
        self.set("top_rated", top_rated, ex=ex)

    def get_user_recommendations(self, user_id):
        """
        Get cached recommendations for a user.
        """
        cache_key = f"user_recommendations:{user_id}"
        return self.get(cache_key)

    def set_user_recommendations(self, user_id, recommendations, ex=1800):
        """
        Cache recommendations for a user.
        Expires after 30 minutes by default.
        """
        cache_key = f"user_recommendations:{user_id}"
        self.set(cache_key, recommendations, ex=ex)

    def invalidate_media_cache(self, media_id):
        """
        Clear cache for a media item when it's updated.
        """
        self.delete(f"media_reviews:{media_id}")
        self.delete("top_rated")

    def invalidate_user_cache(self, user_id):
        """
        Clear cache for a user when their data changes.
        """
        self.delete(f"user_recommendations:{user_id}")

    def clear_all_cache(self):
        """
        Clear all cached data.
        Useful for maintenance or testing.
        """
        if self.use_redis:
            self.redis_client.flushdb()
        else:
            self.fallback_cache.clear()

    def delete_media_cache(self, media_id):
        """
        Delete cache entries related to a specific media item.
        """
        self.invalidate_media_cache(media_id)

    def delete_user_cache(self, user_id):
        """
        Delete cache entries related to a specific user.
        """
        self.invalidate_user_cache(user_id)
