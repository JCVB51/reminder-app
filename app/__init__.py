from flask import Flask

app = Flask(__name__)

from app.routes import reminders_bp
app.register_blueprint(reminders_bp)

from app.database import init_db
init_db()
