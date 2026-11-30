from flask_login import UserMixin
from werkzeug.security import check_password_hash, generate_password_hash

from app.database import get_db_connection


class User(UserMixin):
    """A signed-in person. UserMixin gives Flask-Login the helpers it needs."""

    def __init__(self, id, display_name, email, password_hash, created_at):
        self.id = id
        self.display_name = display_name
        self.email = email
        self.password_hash = password_hash
        self.created_at = created_at

    @staticmethod
    def normalize_email(email):
        """Store and look up emails in one consistent form (lowercase, trimmed)."""
        return email.strip().lower()

    @classmethod
    def from_row(cls, row):
        if row is None:
            return None
        return cls(
            id=row["id"],
            display_name=row["display_name"],
            email=row["email"],
            password_hash=row["password_hash"],
            created_at=row["created_at"],
        )

    @classmethod
    def get_by_id(cls, user_id):
        connection = get_db_connection()
        row = connection.execute(
            "SELECT * FROM users WHERE id = ?",
            (user_id,),
        ).fetchone()
        connection.close()
        return cls.from_row(row)

    @classmethod
    def get_by_email(cls, email):
        connection = get_db_connection()
        row = connection.execute(
            "SELECT * FROM users WHERE email = ?",
            (cls.normalize_email(email),),
        ).fetchone()
        connection.close()
        return cls.from_row(row)

    @classmethod
    def create(cls, display_name, email, password):
        """Hash the password and insert a new user row."""
        from datetime import datetime, timezone

        email = cls.normalize_email(email)
        password_hash = generate_password_hash(password)
        created_at = datetime.now(timezone.utc).isoformat()

        connection = get_db_connection()
        cursor = connection.execute(
            """
            INSERT INTO users (display_name, email, password_hash, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (display_name.strip(), email, password_hash, created_at),
        )
        connection.commit()
        user_id = cursor.lastrowid
        connection.close()
        return cls.get_by_id(user_id)

    def check_password(self, password):
        """Return True if the typed password matches the stored hash."""
        return check_password_hash(self.password_hash, password)
