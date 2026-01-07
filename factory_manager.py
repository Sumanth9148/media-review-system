"""
Simple Factory Pattern for creating objects in the Media Review System.
Provides a clean way to create different types of objects centrally.
"""

from models import Media, User, Review, Notification

class SimpleFactory:
    """
    Simple factory for creating objects.
    Uses static methods for clean, simple object creation.
    No complex inheritance or patterns - just straightforward factory methods.
    """

    @staticmethod
    def create_media(id, title, media_type):
        """
        Create a new Media object.

        Args:
            id (int): Unique identifier for the media
            title (str): Title of the media item
            media_type (str): Type of media (movie, webshow, song)

        Returns:
            Media: A new Media object
        """
        return Media(id, title, media_type)

    @staticmethod
    def create_user(id, username, email, password_hash):
        """
        Create a new User object.

        Args:
            id (int): Unique identifier for the user
            username (str): User's username
            email (str): User's email address
            password_hash (str): Hashed password for security

        Returns:
            User: A new User object
        """
        return User(id, username, email, password_hash)

    @staticmethod
    def create_review(media_id, user_id, rating, comment):
        """
        Create a new Review object.

        Args:
            media_id (int): ID of the media being reviewed
            user_id (int): ID of the user writing the review
            rating (int): Rating from 1-5
            comment (str): User's review comment

        Returns:
            Review: A new Review object
        """
        return Review(media_id, user_id, rating, comment)

    @staticmethod
    def create_notification(user_id, message, notification_type="info", is_read=False):
        """
        Create a new Notification object.

        Args:
            user_id (int): ID of the user to notify
            message (str): Notification message text
            notification_type (str): Type of notification
            is_read (bool): Whether notification has been read

        Returns:
            Notification: A new Notification object
        """
        return Notification(user_id, message, notification_type, is_read)

# Global factory instance for easy access throughout the application
factory = SimpleFactory()