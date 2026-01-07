"""
Business logic for the media review system.
Handles all operations like adding media, reviews, users, etc.
"""

from database import Database
from observer import notifier
from factory_manager import factory
from cache import Cache
from threading_utils import review_processor

# Initialize components
db = Database()
cache = Cache()

def add_media(title, media_type):
    """
    Add a new media item to the system.
    Creates the media object and saves it to database.
    """
    # Create media object
    media_id = len(db.get_all_media()) + 1  # Simple ID generation
    media_obj = factory.create_media(media_id, title, media_type)

    # Save to database
    db.add_media(title, media_type)

    # Notify about new media
    notifier.notify(f"New {media_type} '{title}' added")

    print(f"Media '{title}' added successfully")
    return media_obj

def add_review(media_id, rating, comment, user_id=None):
    """
    Add a review for a media item.
    Validates rating and processes the review.
    """
    # Validate rating
    if not (1 <= rating <= 5):
        raise ValueError("Rating must be between 1 and 5")

    # Process the review (now synchronous)
    review_processor.process_review(media_id, rating, comment, user_id)

    print("Review added successfully")

def add_user(username, email, password_hash):
    """
    Register a new user in the system.
    Checks for duplicates and creates user account.
    """
    # Check if user already exists
    if db.get_user_by_username(username):
        raise ValueError(f"Username '{username}' already exists")
    if db.get_user_by_email(email):
        raise ValueError(f"Email '{email}' already exists")

    # Create user object
    user_id = len(db.get_all_users()) + 1  # Simple ID generation
    user_obj = factory.create_user(user_id, username, email, password_hash)

    # Save to database
    db.add_user(username, email, password_hash)

    # Notify about new user
    notifier.notify(f"Welcome {username}!")

    print(f"User '{username}' registered successfully")
    return user_obj

def list_media():
    """
    Display all media items in the system.
    """
    media_list = db.get_all_media()
    if not media_list:
        print("No media found")
        return

    print("All Media:")
    for media in media_list:
        print(f"ID: {media[0]}, Title: {media[1]}, Type: {media[2]}")

def search_media(title):
    """
    Search for media by title (partial match).
    """
    results = db.search_media(title)
    if not results:
        print(f"No media found matching '{title}'")
        return

    print(f"Search results for '{title}':")
    for media in results:
        print(f"ID: {media[0]}, Title: {media[1]}, Type: {media[2]}")

def top_rated():
    """
    Show the highest rated media items.
    Uses cache for better performance.
    """
    # Check cache first
    cached_result = cache.get_top_rated()
    if cached_result:
        print("Top-rated media (from cache):")
        top_rated_list = cached_result
    else:
        # Get from database
        top_rated_list = db.get_top_rated()
        # Save to cache
        cache.set_top_rated(top_rated_list)
        print("Top-rated media:")

    if not top_rated_list:
        print("No rated media found")
        return

    # Show top 5
    for i, media in enumerate(top_rated_list[:5], 1):
        print(f"{i}. {media[0]} - Rating: {media[1]:.2f}")

def get_recommendations(user_id):
    """
    Get personalized recommendations for a user.
    Based on their review history.
    """
    # Check cache first
    cached_result = cache.get_user_recommendations(user_id)
    if cached_result:
        print(f"Recommendations for user {user_id} (from cache):")
        recommendations = cached_result
    else:
        # Get from database
        recommendations = db.get_user_recommendations(user_id)
        # Save to cache
        cache.set_user_recommendations(user_id, recommendations)
        print(f"Recommendations for user {user_id}:")

    if not recommendations:
        print("No recommendations available")
        return

    for i, rec in enumerate(recommendations, 1):
        print(f"{i}. {rec[0]} - Rating: {rec[1]:.2f}")

def list_users():
    """
    Display all registered users.
    """
    users = db.get_all_users()
    if not users:
        print("No users found")
        return

    print("All Users:")
    for user in users:
        print(f"ID: {user[0]}, Username: {user[1]}, Email: {user[2]}")

def delete_media(media_id):
    """
    Delete a media item and all its reviews from the system.
    Also clears related cache entries.
    """
    # Check if media exists
    media_list = db.get_all_media()
    if not any(media[0] == media_id for media in media_list):
        raise ValueError(f"Media with ID {media_id} not found")

    # Get media title for notification
    media_info = next((media for media in media_list if media[0] == media_id), None)
    title = media_info[1] if media_info else "Unknown"

    # Delete from database
    db.delete_media(media_id)

    # Clear related cache
    cache.delete_media_cache(media_id)

    # Notify about deletion
    notifier.notify(f"Media '{title}' and its reviews deleted")

    print(f"Media '{title}' and all its reviews deleted successfully")

def delete_user(user_id):
    """
    Delete a user and all their reviews and notifications from the system.
    Also clears related cache entries.
    """
    # Check if user exists
    users = db.get_all_users()
    if not any(user[0] == user_id for user in users):
        raise ValueError(f"User with ID {user_id} not found")

    # Get username for notification
    user_info = next((user for user in users if user[0] == user_id), None)
    username = user_info[1] if user_info else "Unknown"

    # Delete from database
    db.delete_user(user_id)

    # Clear related cache
    cache.delete_user_cache(user_id)

    # Notify about deletion
    notifier.notify(f"User '{username}' and their data deleted")

    print(f"User '{username}' and all their data deleted successfully")

def delete_review(review_id):
    """
    Delete a specific review from the system.
    Also clears related cache entries.
    """
    # For now, we'll need to get all reviews to check if it exists
    # In a real system, you'd have a get_review_by_id method
    all_reviews = db.conn.execute("SELECT id FROM reviews").fetchall()
    if not any(review[0] == review_id for review in all_reviews):
        raise ValueError(f"Review with ID {review_id} not found")

    # Delete from database
    db.delete_review(review_id)

    # Clear cache (invalidate top-rated and recommendations)
    cache.clear_all_cache()

    # Notify about deletion
    notifier.notify(f"Review {review_id} deleted")

    print(f"Review {review_id} deleted successfully")

def update_user_review(media_id, user_id, new_rating, new_comment):
    """
    Update a user's existing review for a specific media.
    If no review exists, creates a new one.
    """
    try:
        media_id = int(media_id)
        user_id = int(user_id)
        new_rating = int(new_rating)

        # Validate rating
        if not (1 <= new_rating <= 5):
            print("Error: Rating must be between 1 and 5")
            return

        # Check if media exists
        if not db.media_exists(media_id):
            print(f"Error: Media with ID {media_id} does not exist")
            return

        # Check if user exists
        if not db.user_exists(user_id):
            print(f"Error: User with ID {user_id} does not exist")
            return

        # Check if review exists
        existing_review = db.get_review_by_media_and_user(media_id, user_id)

        if existing_review:
            # Update existing review
            review_id = existing_review[0]
            old_rating = existing_review[1]
            old_comment = existing_review[2]

            db.update_review(review_id, new_rating, new_comment)

            print(f"Updated your review for media {media_id}:")
            print(f"Rating: {old_rating} → {new_rating}")
            print(f"Comment: '{old_comment}' → '{new_comment}'")

            # Clear cache
            cache.invalidate_media_cache(media_id)

        else:
            # Create new review if none exists
            review_processor.process_review(media_id, new_rating, new_comment, user_id)
            print(f"Created new review for media {media_id} with rating {new_rating}")

    except ValueError as e:
        print(f"Error: Invalid input - {e}")
    except Exception as e:
        print(f"Error updating review: {e}")

def validate_media_type(media_type):
    """Validate that media type is one of the allowed values."""
    allowed_types = ['movie', 'webshow', 'song']
    return media_type.lower() in allowed_types

def validate_rating(rating):
    """Validate that rating is between 1 and 5."""
    try:
        rating_int = int(rating)
        return 1 <= rating_int <= 5
    except ValueError:
        return False
