# Episode Pickr

A Flask web application that helps you pick random TV show episodes to watch. Never be stuck wondering what to watch again! The homepage also shows a live random episode preview from the shows in the database.

## Features

- **User Authentication**: Register and log in to your account
- **Episode Picker**: Get a random episode suggestion from your favorite shows
- **Favorites Management**: Save shows for quick access without duplicate entries
- **Watch History**: Track picked episodes and avoid replaying watched episodes
- **Episode Browser**: Open an individual show, season, and episode from the dashboard
- **Responsive Navigation**: Use the desktop controls or mobile hamburger drawer
- **Admin Dashboard**: Administrators can manage shows and user roles
- **Role-Based Access Control**: Different permissions for regular users and admins
- **Custom Theme**: Change the visual style through CSS variables and selectors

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
3. Start the persistent Waitress application server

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

For Windows PowerShell, activate the environment with `venv\Scripts\Activate.ps1`.

## Windows EXE

Episode Pickr can run like a small self-hosted media server: double-click the packaged EXE, then use the browser UI at `http://127.0.0.1:5000`. The EXE starts a Waitress web server and opens the browser automatically. It does not bundle a browser or become a native desktop UI.

From a Windows PowerShell prompt in the project folder, run:

```powershell
.\build_windows.bat
```

The script installs PyInstaller into the virtual environment and creates `dist\EpisodePickr.exe`. It packages the existing `icon.svg` as the application and tray icon. The EXE starts without a console window, opens the browser, and stays available from the system tray. Use the tray menu to reopen the app or exit it.

To create a normal install-once Windows installer, install [Inno Setup](https://jrsoftware.org/isinfo.php), then run:

```powershell
.\build_windows.bat
.\build_installer.bat
```

This creates `installer\EpisodePickr-Setup.exe`, which installs a Start Menu shortcut and optionally a desktop shortcut. The installer is per-user and does not require administrator rights. The SQLite database is stored beside the installed EXE, so back up `database.db` before uninstalling or upgrading. To include existing data, copy the current `database.db` into the installed application folder before launching it.

Windows Defender or SmartScreen may show a warning for locally built unsigned executables. A code-signing certificate is needed for a smoother installer experience.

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
├── build_windows.bat      # Build a portable Windows EXE
├── build_installer.bat    # Build the Inno Setup installer
├── EpisodePickr.iss       # Inno Setup installer definition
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
4. **Pick Episodes**: Use the picker to get a random unwatched episode
5. **Browse Episodes**: Expand a show on the dashboard and choose a specific episode
6. **Manage Favorites**: Add shows from watch history and pick from favorites
7. **View History**: See picked episodes, mark shows as favorites, or remove records

The picker accepts direct episode links in this format:
`/picker?show=Show%20Name&season=1&episode=2`. A watched episode cannot be selected again.

## Configuration

Configuration is set in `config.py`. Key settings:

- `SECRET_KEY`: Used for session management (change in production)
- `SQLALCHEMY_DATABASE_URI`: Database connection string
- `SQLALCHEMY_TRACK_MODIFICATIONS`: SQLAlchemy configuration

## Notes

- The first registered user is automatically assigned the "admin" role
- Subsequent users are assigned the "user" role by default
- Admins can promote/demote users or delete accounts
- The application runs through Waitress on port `5000` for a persistent production-style process
- See [THEMING.md](THEMING.md) for visual customization guidance
