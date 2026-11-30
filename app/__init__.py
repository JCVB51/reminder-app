import os

from dotenv import load_dotenv
from flask import Flask
from flask_login import LoginManager
from flask_wtf import CSRFProtect

from app.database import init_db


csrf = CSRFProtect()
login_manager = LoginManager()
login_manager.login_view = "auth.login"
login_manager.login_message = "Please sign in to view your reminders."
login_manager.login_message_category = "error"


def create_app():
    # Load SECRET_KEY and other settings from a local .env file (not committed).
    load_dotenv()

    app = Flask(__name__)
    secret_key = os.environ.get("SECRET_KEY")
    if not secret_key:
        raise RuntimeError(
            "SECRET_KEY is missing. Copy .env.example to .env and set a secret value."
        )
    app.config["SECRET_KEY"] = secret_key

    csrf.init_app(app)
    login_manager.init_app(app)

    from app.models import User

    @login_manager.user_loader
    def load_user(user_id):
        # Flask-Login stores the user id in the session cookie and reloads here.
        return User.get_by_id(int(user_id))

    from app.auth import auth_bp
    from app.routes import reminders_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(reminders_bp)

    init_db()
    return app
