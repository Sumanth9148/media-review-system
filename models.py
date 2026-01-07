"""
Data models for the Media Review System.
Simple classes that represent the main data structures.
"""

class Media:
    """
    Represents a media item (movie, webshow, song).
    Stores basic information about media content.
    """
    def __init__(self, id, title, type):
        """
        Initialize a Media object.

        Args:
            id (int): Unique identifier for the media
            title (str): Name of the media item
            type (str): Type of media (movie, webshow, song)
        """
        self.id = id
        self.title = title
        self.type = type

    def to_dict(self):
        """
        Convert media object to dictionary format.
        Useful for JSON serialization or data transfer.

        Returns:
            dict: Dictionary representation of the media
        """
        return {
            "id": self.id,
            "title": self.title,
            "type": self.type
        }

class User:
    """
    Represents a user of the system.
    Stores user account information and credentials.
    """
    def __init__(self, id, username, email, password_hash):
        """
        Initialize a User object.

        Args:
            id (int): Unique identifier for the user
            username (str): User's chosen username
            email (str): User's email address
            password_hash (str): Hashed password for security
        """
        self.id = id
        self.username = username
        self.email = email
        self.password_hash = password_hash

    def to_dict(self):
        """
        Convert user object to dictionary format.
        Useful for JSON serialization or data transfer.

        Returns:
            dict: Dictionary representation of the user
        """
        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "password_hash": self.password_hash
        }

class Review:
    """
    Represents a user's review of a media item.
    Contains rating and comment information.
    """
    def __init__(self, media_id, user_id, rating, comment):
        """
        Initialize a Review object.

        Args:
            media_id (int): ID of the media being reviewed
            user_id (int): ID of the user writing the review
            rating (int): Rating from 1-5 stars
            comment (str): User's written review/comment
        """
        self.media_id = media_id
        self.user_id = user_id
        self.rating = rating
        self.comment = comment

    def to_dict(self):
        """
        Convert review object to dictionary format.
        Useful for JSON serialization or data transfer.

        Returns:
            dict: Dictionary representation of the review
        """
        return {
            "media_id": self.media_id,
            "user_id": self.user_id,
            "rating": self.rating,
            "comment": self.comment
        }

class Notification:
    """
    Represents a notification message for a user.
    Used for alerts and system messages.
    """
    def __init__(self, user_id, message, type, is_read=False):
        """
        Initialize a Notification object.

        Args:
            user_id (int): ID of the user to notify
            message (str): The notification message text
            type (str): Type of notification (info, warning, etc.)
            is_read (bool): Whether the user has read this notification
        """
        self.user_id = user_id
        self.message = message
        self.type = type
        self.is_read = is_read

    def to_dict(self):
        """
        Convert notification object to dictionary format.
        Useful for JSON serialization or data transfer.

        Returns:
            dict: Dictionary representation of the notification
        """
        return {
            "user_id": self.user_id,
            "message": self.message,
            "type": self.type,
            "is_read": self.is_read
        }
