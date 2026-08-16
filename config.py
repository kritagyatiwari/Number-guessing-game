"""
Application configuration.

All settings are pulled from environment variables (loaded from a .env file
via python-dotenv) so secrets never live directly in the source code.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load variables from a .env file, if one exists, into the environment.
load_dotenv()

# Absolute path to this project's root folder.
BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    """Base Flask configuration."""

    # Used by Flask to sign session cookies and the "remember me" token.
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-change-me")

    # SQLite database stored inside the instance/ folder.
    # Use pathlib for better path handling across platforms.
    instance_path = Path(BASE_DIR) / "instance"
    instance_path.mkdir(exist_ok=True)
    db_file = instance_path / "database.db"
    
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL", f"sqlite:///{db_file}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Whether Flask's debug mode / auto-reload is enabled.
    DEBUG = os.environ.get("FLASK_DEBUG", "True").lower() == "true"

    # How long a "remember me" login cookie stays valid, in days.
    REMEMBER_COOKIE_DURATION_DAYS = 14


# ---------------------------------------------------------------------------
# Game difficulty settings
#
# Kept here (rather than hard-coded inside the game logic) so difficulty
# levels are easy to tweak or extend later without touching business logic.
# ---------------------------------------------------------------------------
DIFFICULTY_LEVELS = {
    "easy": {
        "label": "Easy",
        "min_number": 1,
        "max_number": 50,
        "attempts_allowed": 10,
        "base_score": 100,
    },
    "medium": {
        "label": "Medium",
        "min_number": 1,
        "max_number": 100,
        "attempts_allowed": 7,
        "base_score": 200,
    },
    "hard": {
        "label": "Hard",
        "min_number": 1,
        "max_number": 500,
        "attempts_allowed": 10,
        "base_score": 300,
    },
}
