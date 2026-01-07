# Media Review System

A simple CLI-based Media Review System built with Python. Users can review movies, web shows, and songs with ratings and comments.

## Features

- **User Management**: Register users and track their reviews
- **Media Management**: Store movies, web shows, and songs
- **Review System**: Rate media 1-5 stars with comments
- **Search & Browse**: Find media and view top-rated content
- **Recommendations**: Get personalized media suggestions
- **Simple Caching**: Fast access using Redis or in-memory cache
- **Notifications**: Basic console notifications for activities

## Technologies Used

- **Python** - Main programming language
- **SQLite** - Simple database for data storage
- **Redis** - Optional caching for better performance
- **Basic Threading** - Simple concurrent review processing

## Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. (Optional) Start Redis server for caching:
```bash
redis-server
```

## Usage

### Basic Commands

| Command | Description | Example |
|---------|-------------|---------|
| `--list` | Show all media | `python media_review.py --list` |
| `--search "title"` | Search media by title | `python media_review.py --search "Matrix"` |
| `--add-media "title" type` | Add new media | `python media_review.py --add-media "Inception" movie` |
| `--review id rating "comment" user_id` | Add review | `python media_review.py --review 1 5 "Great movie!" 1` |
| `--top-rated` | Show highest rated media | `python media_review.py --top-rated` |
| `--recommend user_id` | Get recommendations | `python media_review.py --recommend 1` |
| `--add-user username email password` | Register user | `python media_review.py --add-user john john@email.com pass123` |
| `--list-users` | Show all users | `python media_review.py --list-users` |

## Project Structure

```
media_review_system/
├── media_review.py      # Main CLI interface
├── services.py          # Business logic layer
├── database.py          # SQLite database operations
├── models.py            # Data model classes
├── cache.py             # Redis/in-memory caching
├── factory_manager.py   # Simple object factory
├── observer.py          # Basic notification system
├── threading_utils.py   # Simple review processing
├── requirements.txt     # Python dependencies
└── media.db            # SQLite database file
```

## How It Works

1. **Add Media**: Use `--add-media` to add movies, shows, or songs
2. **Register Users**: Use `--add-user` to create user accounts
3. **Add Reviews**: Use `--review` to rate and comment on media
4. **Browse Content**: Use `--list`, `--search`, or `--top-rated`
5. **Get Recommendations**: Use `--recommend` for personalized suggestions

## Simple Architecture

- **CLI Layer** (`media_review.py`): Command-line interface
- **Service Layer** (`services.py`): Business logic and coordination
- **Data Layer** (`database.py`): SQLite database operations
- **Cache Layer** (`cache.py`): Redis or memory caching
- **Factory Layer** (`factory_manager.py`): Object creation
- **Notification Layer** (`observer.py`): Simple notifications
- **Threading Layer** (`threading_utils.py`): Basic concurrent processing
| `--list` | View all media | `python media_review.py --list` |
| `--search <title>` | Search media by title | `python media_review.py --search "Inception"` |
| `--review <media_id> <rating> <comment>` | Add a review | `python media_review.py --review 1 5 "Amazing movie!"` |
| `--top-rated` | Get top-rated media | `python media_review.py --top-rated` |
| `--recommend <user_id>` | Get recommendations | `python media_review.py --recommend 1` |

### Additional Commands

| Command | Description | Example |
|---------|-------------|---------|
| `--add-user <username> <email> <password>` | Add new user | `python media_review.py --add-user john john@example.com pass123` |
| `--add-media <title> <type>` | Add new media | `python media_review.py --add-media "The Matrix" movie` |
| `--list-users` | List all users | `python media_review.py --list-users` |
| `--notify <user_id> <message> <type>` | Send notification | `python media_review.py --notify 1 "Welcome!" welcome` |
| `--get-notifications <user_id>` | Get user notifications | `python media_review.py --get-notifications 1` |
| `--mark-read <notification_id>` | Mark notification as read | `python media_review.py --mark-read 1` |
| `--unread-count <user_id>` | Get unread notification count | `python media_review.py --unread-count 1` |

## Architecture

### Design Patterns Implemented

1. **Factory Pattern**:
   - `MediaFactory`: Creates different types of media objects
   - `UserFactory`: Creates user objects
   - `NotificationFactory`: Creates notification objects
   - `ObjectFactory`: Generic factory for all object types

2. **Observer Pattern**:
   - `ReviewNotifier`: Manages observers and notifications
   - `ConsoleObserver`: Prints notifications to console
   - `DatabaseObserver`: Stores notifications in database
   - `EmailObserver`: Sends email notifications (mock implementation)

### Database Schema

- **users**: User accounts with authentication
- **media**: Movies, web shows, and songs
- **reviews**: User ratings and comments
- **notifications**: User notifications and alerts

### Caching Strategy

- **Redis** is used to cache:
  - Media reviews (5-minute expiration)
  - Top-rated media (10-minute expiration)
  - User recommendations (15-minute expiration)

### Multithreading

- Review submissions are processed asynchronously using a thread pool
- Ensures concurrent review handling without blocking the main thread

## Example Usage

```bash
# Add a user
python media_review.py --add-user alice alice@example.com password123

# Add media
python media_review.py --add-media "Inception" movie
python media_review.py --add-media "Breaking Bad" webshow
python media_review.py --add-media "Bohemian Rhapsody" song

# List all media
python media_review.py --list

# Add reviews
python media_review.py --review 1 5 "Mind-bending masterpiece!"
python media_review.py --review 2 5 "Best show ever!"
python media_review.py --review 3 4 "Great song!"

# Get top-rated media
python media_review.py --top-rated

# Get recommendations for user 1
python media_review.py --recommend 1

# Check notifications
python media_review.py --get-notifications 1
```

## Development

### Project Structure

```
media_review_system/
├── media_review.py      # Main CLI application
├── database.py          # Database operations
├── models.py            # Data models and factories
├── services.py          # Business logic
├── observer.py          # Observer pattern implementation
├── cache.py             # Redis caching
├── threading_utils.py   # Multithreading utilities
├── factory_manager.py   # Factory pattern manager
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

### Running Tests

```bash
# Test database functionality
python -c "from database import Database; db = Database(); print('Database OK')"

# Test factory pattern
python -c "from factory_manager import factory_manager; media = factory_manager.create_media('movie', 'Test'); print(media)"

# Test observer pattern
python -c "from observer import ReviewNotifier; notifier = ReviewNotifier(); print('Observer OK')"
```

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes and commit: `git commit -am 'Add feature'`
4. Push to the branch: `git push origin feature-name`
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.