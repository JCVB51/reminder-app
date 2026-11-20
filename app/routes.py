from flask import Blueprint, render_template, request, redirect, url_for
from app.database import get_db_connection

reminders_bp = Blueprint('reminders', __name__)


@reminders_bp.route('/')
@reminders_bp.route('/index')
def index():
    connection = get_db_connection()

    reminders = connection.execute("""
        SELECT *
        FROM reminders
        WHERE completed = 0
        ORDER BY date, time
    """).fetchall()

    completed_reminders = connection.execute("""
        SELECT *
        FROM reminders
        WHERE completed = 1
        ORDER BY date, time
    """).fetchall()

    category_count = {
        'self': 0,
        'work': 0,
        'birthdays': 0,
        'events': 0
    }

    for reminder in reminders:
        category = reminder['category']
        category_count[category] += 1

    total_reminders = len(reminders)
    connection.close()

    return render_template('index.html', reminders = reminders, category_count = category_count, total_reminders=total_reminders, completed_reminders=completed_reminders)

@reminders_bp.route('/add', methods = ['POST'])
def add_reminder():
    text = request.form['reminder']
    date = request.form['date']
    time = request.form['time']
    category = request.form['category']

    connection = get_db_connection()
    connection.execute(
        """ INSERT INTO reminders (text, date, time, category) VALUES (?, ?, ?, ?) """, (text, date, time, category))
    connection.commit()
    connection.close()

    return redirect(url_for('reminders.index'))

@reminders_bp.route('/complete/<int:reminder_id>', methods=['POST'])
def complete_reminder(reminder_id):
    connection = get_db_connection()
    connection.execute("""
        UPDATE reminders
        SET completed = 1
        WHERE id = ? """, (reminder_id,)
    )
    connection.commit()
    connection.close()

    return redirect(url_for('reminders.index'))

@reminders_bp.route('/delete/<int:reminder_id>', methods=['POST'])
def delete_reminder(reminder_id):
    connection= get_db_connection()
    connection.execute("""
        DELETE from reminders
        WHERE id = ? """, (reminder_id,)
    )
    connection.commit()
    connection.close()

    return redirect(url_for('reminders.index'))
