"""
Simple notification system for the Media Review System.
Provides basic notifications without complex observer patterns.
"""

class NotificationManager:
    """
    Simple notification manager that handles system messages.
    Currently prints notifications to console for simplicity.
    """

    def __init__(self):
        """
        Initialize the notification manager.
        No complex setup needed for basic console notifications.
        """
        pass

    def notify(self, message, user_id=None, notification_type="info"):
        """
        Send a notification message.

        This is a simplified notification system that just prints to console.
        In a real application, this could send emails, push notifications, etc.

        Args:
            message (str): The notification message to display
            user_id (int, optional): ID of user to notify (currently unused)
            notification_type (str): Type of notification (info, warning, etc.)
        """
        print(f"NOTIFICATION: {message}")

# Global instance for easy access throughout the application
notifier = NotificationManager()
