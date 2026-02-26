# Episode Pickr

A Flask web application that helps you pick random TV show episodes to watch. Never be stuck wondering what to watch again!

## Features

- **User Authentication**: Register and log in to your account
- **Episode Picker**: Get a random episode suggestion from your favorite shows
- **Favorites Management**: Mark shows as favorites for quick access
- **Watch History**: Track which episodes you've picked
- **Admin Dashboard**: Administrators can manage shows and user roles
- **Role-Based Access Control**: Different permissions for regular users and admins

## Requirements

- Python 3.8 or higher
- pip (Python package manager)

## Installation & Running

### Quick Start

**On Linux/macOS:**
```bash
./run.sh
```

**On Windows:**
```bash
run.bat
```

**On Fish shell:**
```bash
./run.fish
```

These scripts will:
1. Create a Python virtual environment (if needed)
2. Install all dependencies from `requirements.txt`
3. Start the Flask application

The app will be available at `http://0.0.0.0:5000`

### Manual Setup

If you prefer to set up manually:

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py
```

## Project Structure

```
episode_pickr/
├── app.py                 # Main Flask application and routes
├── models.py              # Database models (User, Show, History, Favorite)
├── forms.py               # WTForms form definitions
├── config.py              # Flask configuration
├── requirements.txt       # Python dependencies
├── seed.py                # Database seeding script (optional)
├── templates/             # HTML templates
├── static/                # CSS, JavaScript, and static assets
├── run.sh                 # Linux/macOS run script
├── run.bat                # Windows run script
└── run.fish               # Fish shell run script
```

## Database

The application uses SQLite for local development. The database file (`database.db`) is created automatically on first run.

### Database Models

- **User**: Stores user accounts with roles (user, admin, dev)
- **Show**: TV show information (title, seasons, episodes per season)
- **History**: Tracks picked episodes per user
- **Favorite**: Stores user's favorite shows

## Usage

1. **Register**: Create a new account with a username and password
2. **Login**: Sign in with your credentials
3. **Add Shows**: If you're an admin, add TV shows to the database
4. **Pick Episodes**: Use the picker to get a random episode suggestion
5. **Manage Favorites**: Save and organize your favorite shows
6. **View History**: See all episodes you've picked

## Configuration

Configuration is set in `config.py`. Key settings:

- `SECRET_KEY`: Used for session management (change in production)
- `SQLALCHEMY_DATABASE_URI`: Database connection string
- `SQLALCHEMY_TRACK_MODIFICATIONS`: SQLAlchemy configuration

## Notes

- The first registered user is automatically assigned the "admin" role
- Subsequent users are assigned the "user" role by default
- Admins can promote/demote users or delete accounts
- The application runs in debug mode set to `False` by default
