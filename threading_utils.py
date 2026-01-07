"""
Simple threading implementation for the Media Review System.
Uses basic Python threading for concurrent review processing.
"""

import threading
from database import Database
from cache import Cache

class SimpleReviewProcessor:
    """
    Simple threaded review processor.
    Uses basic threading - one thread per review.
    Easy to understand and demonstrates threading concepts.
    """

    def __init__(self):
        """
        Initialize the review processor with database and cache connections.
        Also creates a lock for thread-safe database operations.
        """
        self.db = Database()
        self.cache = Cache()
        self.lock = threading.Lock()  # Simple lock for thread safety

    def process_review(self, media_id, rating, comment, user_id=None):
        """
        Process a review in a separate thread.

        This demonstrates basic threading: creates a thread for each review,
        runs the processing in the background, but waits for completion.

        Args:
            media_id (int): ID of the media being reviewed
            rating (int): Rating from 1-5
            comment (str): User's review comment
            user_id (int, optional): ID of the user writing the review
        """
        # Create and start a thread for this review
        review_thread = threading.Thread(
            target=self._process_review_task,
            args=(media_id, rating, comment, user_id)
        )
        review_thread.start()

        # Wait for thread to complete (maintains synchronous behavior)
        review_thread.join()

    def _process_review_task(self, media_id, rating, comment, user_id):
        """
        The actual review processing task that runs in the thread.

        This private method contains the core review processing logic
        and ensures thread-safe database operations.

        Args:
            media_id (int): ID of the media being reviewed
            rating (int): Rating from 1-5
            comment (str): User's review comment
            user_id (int, optional): ID of the user writing the review
        """
        # Use lock to ensure thread-safe database operations
        with self.lock:
            # Save review to database
            self.db.add_review(media_id, rating, comment, user_id)

            # Clear related cache to ensure fresh data
            self.cache.invalidate_media_cache(media_id)

        # Simple notification (thread-safe print)
        print(f"Review processed for media {media_id}")

# Global instance for easy access throughout the application
review_processor = SimpleReviewProcessor()