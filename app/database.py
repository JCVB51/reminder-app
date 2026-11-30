import sqlite3
from pathlib import Path

# Project root is one level above the app/ package.
BASE_DIR = Path(__file__).resolve().parent.parent
INSTANCE_DIR = BASE_DIR / "instance"
DATABASE = INSTANCE_DIR / "reminders.db"


def get_db_connection():
    """Open SQLite and turn on foreign-key checks for this connection."""
    connect = sqlite3.connect(DATABASE)
    connect.row_factory = sqlite3.Row
    # SQLite does not enforce foreign keys unless we turn this on each time.
    connect.execute("PRAGMA foreign_keys = ON")
    return connect


def init_db():
    """Create the instance folder and tables if they do not exist yet."""
    INSTANCE_DIR.mkdir(parents=True, exist_ok=True)

    connect = get_db_connection()

    connect.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            display_name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    connect.execute("""
        CREATE TABLE IF NOT EXISTS reminders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            text TEXT NOT NULL,
            date TEXT NOT NULL,
            time TEXT NOT NULL,
            category TEXT NOT NULL,
            completed INTEGER DEFAULT 0,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    """)

    connect.commit()
    connect.close()
