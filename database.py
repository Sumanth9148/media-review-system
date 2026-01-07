"""
Simple SQLite database for the media review system.
Handles all data storage and retrieval operations.
"""

import sqlite3

class Database:
    """
    Simple database class using SQLite.
    Manages media, users, reviews, and notifications.
    """
    def __init__(self, db_name="media.db"):
        """Connect to SQLite database and create tables if needed."""
        self.conn = sqlite3.connect(db_name, check_same_thread=False)
        self.create_tables()

    def create_tables(self):
        """Create all necessary database tables."""
        # Media table - stores movies, shows, songs
        self.conn.execute("""
        CREATE TABLE IF NOT EXISTS media (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            type TEXT
        )
        """)

        # Reviews table - stores user reviews for media
        self.conn.execute("""
        CREATE TABLE IF NOT EXISTS reviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            media_id INTEGER,
            user_id INTEGER,
            rating INTEGER,
            comment TEXT,
            FOREIGN KEY (media_id) REFERENCES media (id),
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
        """)

        # Users table - stores user accounts
        self.conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            email TEXT UNIQUE,
            password_hash TEXT
        )
        """)

        # Notifications table - stores user notifications
        self.conn.execute("""
        CREATE TABLE IF NOT EXISTS notifications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            message TEXT,
            type TEXT,
            is_read INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
        """)

        self.conn.commit()

    def add_media(self, title, media_type):
        """Add a new media item to the database."""
        self.conn.execute(
            "INSERT INTO media (title, type) VALUES (?, ?)",
            (title, media_type)
        )
        self.conn.commit()

    def add_review(self, media_id, rating, comment, user_id=None):
        """Add a review for a media item."""
        self.conn.execute(
            "INSERT INTO reviews (media_id, user_id, rating, comment) VALUES (?, ?, ?, ?)",
            (media_id, user_id, rating, comment)
        )
        self.conn.commit()

    def get_all_media(self):
        """Get all media items from database."""
        return self.conn.execute("SELECT * FROM media").fetchall()

    def add_user(self, username, email, password_hash):
        """Add a new user to the database."""
        self.conn.execute(
            "INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)",
            (username, email, password_hash)
        )
        self.conn.commit()

    def get_user_by_username(self, username):
        """Find a user by their username."""
        return self.conn.execute(
            "SELECT * FROM users WHERE username = ?",
            (username,)
        ).fetchone()

    def get_user_by_email(self, email):
        """Find a user by their email."""
        return self.conn.execute(
            "SELECT * FROM users WHERE email = ?",
            (email,)
        ).fetchone()

    def get_all_users(self):
        """Get all users from database."""
        return self.conn.execute("SELECT * FROM users").fetchall()

    def add_notification(self, user_id, message, notification_type):
        """Add a notification for a user."""
        self.conn.execute(
            "INSERT INTO notifications (user_id, message, type) VALUES (?, ?, ?)",
            (user_id, message, notification_type)
        )
        self.conn.commit()

    def get_user_notifications(self, user_id):
        """Get all notifications for a user."""
        return self.conn.execute(
            "SELECT * FROM notifications WHERE user_id = ? ORDER BY created_at DESC",
            (user_id,)
        ).fetchall()

    def mark_notification_as_read(self, notification_id):
        """Mark a notification as read."""
        self.conn.execute(
            "UPDATE notifications SET is_read = 1 WHERE id = ?",
            (notification_id,)
        )
        self.conn.commit()

    def get_unread_notifications_count(self, user_id):
        """Count unread notifications for a user."""
        result = self.conn.execute(
            "SELECT COUNT(*) FROM notifications WHERE user_id = ? AND is_read = 0",
            (user_id,)
        ).fetchone()
        return result[0] if result else 0

    def search_media(self, title):
        """Search for media by title (partial match)."""
        return self.conn.execute(
            "SELECT * FROM media WHERE title LIKE ?",
            ('%' + title + '%',)
        ).fetchall()

    def get_top_rated(self):
        """Get media sorted by average rating."""
        return self.conn.execute("""
        SELECT media.title, AVG(reviews.rating) as avg_rating
        FROM media JOIN reviews ON media.id = reviews.media_id
        GROUP BY media.id
        ORDER BY avg_rating DESC
        """).fetchall()

    def get_user_recommendations(self, user_id):
        """Get simple recommendations for a user."""
        # First try: Get highly rated media user hasn't reviewed
        recommendations = self.conn.execute("""
        SELECT media.title, AVG(reviews.rating) as avg_rating, COUNT(*) as review_count
        FROM media
        JOIN reviews ON media.id = reviews.media_id
        WHERE media.id NOT IN (
            SELECT media_id FROM reviews WHERE user_id = ?
        )
        GROUP BY media.id
        HAVING AVG(reviews.rating) >= 4.0
        ORDER BY avg_rating DESC
        LIMIT 5
        """, (user_id,)).fetchall()

        # If not enough recommendations, add top-rated media
        if len(recommendations) < 5:
            additional = self.conn.execute("""
            SELECT media.title, AVG(reviews.rating) as avg_rating, COUNT(*) as review_count
            FROM media
            JOIN reviews ON media.id = reviews.media_id
            GROUP BY media.id
            ORDER BY avg_rating DESC
            LIMIT ?
            """, (5 - len(recommendations),)).fetchall()

            recommendations.extend(additional)

        return recommendations

    def delete_media(self, media_id):
        """Delete a media item and all its associated reviews."""
        # Delete associated reviews first (due to foreign key constraint)
        self.conn.execute("DELETE FROM reviews WHERE media_id = ?", (media_id,))
        # Delete the media item
        self.conn.execute("DELETE FROM media WHERE id = ?", (media_id,))
        self.conn.commit()

    def delete_user(self, user_id):
        """Delete a user and all their associated reviews and notifications."""
        # Delete associated reviews first
        self.conn.execute("DELETE FROM reviews WHERE user_id = ?", (user_id,))
        # Delete associated notifications
        self.conn.execute("DELETE FROM notifications WHERE user_id = ?", (user_id,))
        # Delete the user
        self.conn.execute("DELETE FROM users WHERE id = ?", (user_id,))
        self.conn.commit()

    def delete_review(self, review_id):
        """Delete a specific review."""
        self.conn.execute("DELETE FROM reviews WHERE id = ?", (review_id,))
        self.conn.commit()

    def get_review_by_media_and_user(self, media_id, user_id):
        """Get a specific review by media ID and user ID."""
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT id, rating, comment FROM reviews
            WHERE media_id = ? AND user_id = ?
        """, (media_id, user_id))
        return cursor.fetchone()

    def media_exists(self, media_id):
        """Check if a media item exists by ID."""
        result = self.conn.execute(
            "SELECT id FROM media WHERE id = ?",
            (media_id,)
        ).fetchone()
        return result is not None

    def user_exists(self, user_id):
        """Check if a user exists by ID."""
        result = self.conn.execute(
            "SELECT id FROM users WHERE id = ?",
            (user_id,)
        ).fetchone()
        return result is not None

    def review_exists(self, review_id):
        """Check if a review exists by ID."""
        result = self.conn.execute(
            "SELECT id FROM reviews WHERE id = ?",
            (review_id,)
        ).fetchone()
        return result is not None

    def update_review(self, review_id, rating, comment):
        """Update an existing review with new rating and comment."""
        self.conn.execute("""
            UPDATE reviews
            SET rating = ?, comment = ?
            WHERE id = ?
        """, (rating, comment, review_id))
        self.conn.commit()
