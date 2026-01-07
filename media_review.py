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

    # Parse the command line arguments
    args = parser.parse_args()

    try:
        # Handle different commands based on arguments
        if args.list:
            # Show all media items
            list_media()

        elif args.search:
            # Search for media by title
            search_media(args.search)

        elif args.review:
            # Add a review to media
            media_id, rating, comment, user_id = args.review
            if not (1 <= int(rating) <= 5):
                raise ValueError("Rating must be between 1 and 5")
            add_review(int(media_id), int(rating), comment, int(user_id))

        elif args.top_rated:
            # Show highest rated media
            top_rated()

        elif args.recommend:
            # Get personalized recommendations
            get_recommendations(args.recommend)

        elif args.add_user:
            # Register a new user
            username, email, password = args.add_user
            add_user(username, email, password)

        elif args.add_media:
            # Add a new media item
            title, media_type = args.add_media
            add_media(title, media_type)

        elif args.list_users:
            # Show all registered users
            list_users()

        elif args.delete_media:
            # Delete a media item
            delete_media(args.delete_media)

        elif args.delete_user:
            # Delete a user
            delete_user(args.delete_user)

        elif args.delete_review:
            # Delete a review
            delete_review(args.delete_review)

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
