from flask import Flask

from app.database import init_db
from app.routes import reminders_bp


def create_app():
    app = Flask(__name__)
    app.register_blueprint(reminders_bp)
    init_db()
    return app
