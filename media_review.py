"""
Main CLI interface for the Media Review System.
Handles command-line arguments and calls appropriate service functions.
"""

import argparse
from services import *

def main():
    """
    Main function and the entry point of the application.
    """
    # Create argument parser with description
    parser = argparse.ArgumentParser(description="Media Review System")

    # Add arguments for different commands
    parser.add_argument("--list", action="store_true", help="View all media")
    parser.add_argument("--search", help="Search media by title")
    parser.add_argument("--review", nargs=4, metavar=("media_id", "rating", "comment", "user_id"),
                       help="Add a review (media_id, rating 1-5, comment, user_id)")
    parser.add_argument("--top-rated", action="store_true", help="Get top-rated media")
    parser.add_argument("--recommend", type=int, metavar="user_id", help="Get recommendations for user")
    parser.add_argument("--add-user", nargs=3, metavar=("username", "email", "password"),
                       help="Add a new user")
    parser.add_argument("--add-media", nargs=2, metavar=("title", "type"),
                       help="Add new media (type: movie/webshow/song)")
    parser.add_argument("--list-users", action="store_true", help="List all users")
    parser.add_argument("--delete-media", type=int, metavar="media_id",
                       help="Delete a media item and all its reviews")
    parser.add_argument("--delete-user", type=int, metavar="user_id",
                       help="Delete a user and all their data")
    parser.add_argument("--delete-review", type=int, metavar="review_id",
                       help="Delete a specific review")
    parser.add_argument("--update-my-review", nargs=4,
                       metavar=("media_id", "user_id", "rating", "comment"),
                       help="Update your existing review for a media (or create if none exists)")

    # Parse the command line arguments
    args = parser.parse_args()

    try:
        # Handle different commands based on arguments
        if args.list:
            # Show all media items
            list_media()

        elif args.search:
            # Search for media by title
            try:
                search_term = args.search

                if not search_term.strip():
                    print("Error: Search term cannot be empty")
                    return

                search_media(search_term.strip())

            except Exception as e:
                print(f"Error searching media: {e}")

        elif args.review:
            # Add a review to media
            try:
                media_id, rating, comment, user_id = args.review

                # Convert and validate inputs
                media_id_int = int(media_id)
                rating_int = int(rating)
                user_id_int = int(user_id)

                # Validate rating range
                if not validate_rating(rating):
                    print("Error: Rating must be an integer between 1 and 5")
                    return

                # Check if media exists
                if not db.media_exists(media_id_int):
                    print(f"Error: Media with ID {media_id_int} does not exist")
                    print("Use --list to see available media IDs")
                    return

                # Check if user exists
                if not db.user_exists(user_id_int):
                    print(f"Error: User with ID {user_id_int} does not exist")
                    print("Use --list-users to see available user IDs")
                    return

                # Add the review
                add_review(media_id_int, rating_int, comment, user_id_int)

            except ValueError as e:
                print(f"Error: Invalid input format - {e}")
                print("Usage: --review <media_id> <rating> <comment> <user_id>")
                print("Example: --review 1 5 \"Great movie!\" 1")

        elif args.top_rated:
            # Show highest rated media
            top_rated()

        elif args.recommend:
            # Get personalized recommendations
            try:
                user_id = args.recommend

                # Check if user exists
                if not db.user_exists(user_id):
                    print(f"Error: User with ID {user_id} does not exist")
                    print("Use --list-users to see available user IDs")
                    return

                get_recommendations(user_id)

            except Exception as e:
                print(f"Error getting recommendations: {e}")

        elif args.add_user:
            # Register a new user
            try:
                username, email, password = args.add_user

                # Validate inputs are not empty
                if not username.strip():
                    print("Error: Username cannot be empty")
                    return

                if not email.strip():
                    print("Error: Email cannot be empty")
                    return

                if not password.strip():
                    print("Error: Password cannot be empty")
                    return

                # Basic email validation
                if '@' not in email or '.' not in email:
                    print("Error: Invalid email format")
                    return

                add_user(username.strip(), email.strip(), password)

            except ValueError as e:
                print(f"Error: Invalid input - {e}")
                print("Usage: --add-user <username> <email> <password>")
                print("Example: --add-user alice alice@email.com password123")

        elif args.add_media:
            # Add a new media item
            try:
                title, media_type = args.add_media

                # Validate media type
                if not validate_media_type(media_type):
                    print("Error: Invalid media type")
                    print("Allowed types: movie, webshow, song")
                    return

                # Validate title is not empty
                if not title.strip():
                    print("Error: Media title cannot be empty")
                    return

                add_media(title.strip(), media_type.lower())

            except ValueError as e:
                print(f"Error: Invalid input - {e}")
                print("Usage: --add-media <title> <type>")
                print("Example: --add-media \"Inception\" movie")

        elif args.list_users:
            # Show all registered users
            list_users()

        elif args.delete_media:
            # Delete a media item
            try:
                media_id = args.delete_media

                # Check if media exists
                if not db.media_exists(media_id):
                    print(f"Error: Media with ID {media_id} does not exist")
                    print("Use --list to see available media IDs")
                    return

                delete_media(media_id)

            except Exception as e:
                print(f"Error deleting media: {e}")

        elif args.delete_user:
            # Delete a user
            try:
                user_id = args.delete_user

                # Check if user exists
                if not db.user_exists(user_id):
                    print(f"Error: User with ID {user_id} does not exist")
                    print("Use --list-users to see available user IDs")
                    return

                delete_user(user_id)

            except Exception as e:
                print(f"Error deleting user: {e}")

        elif args.delete_review:
            # Delete a review
            try:
                review_id = args.delete_review

                # Check if review exists
                if not db.review_exists(review_id):
                    print(f"Error: Review with ID {review_id} does not exist")
                    return

                delete_review(review_id)

            except Exception as e:
                print(f"Error deleting review: {e}")

        elif args.update_my_review:
            # Update user's review for specific media
            media_id, user_id, rating, comment = args.update_my_review
            update_user_review(media_id, user_id, rating, comment)

        else:
            # No valid command provided, show help
            parser.print_help()

    except ValueError as e:
        # Handle invalid input values
        print(f"Error: {e}")
    except Exception as e:
        # Handle any other unexpected errors
        print(f"An unexpected error occurred: {e}")

# Run main function when script is executed directly
if __name__ == "__main__":
    main()
