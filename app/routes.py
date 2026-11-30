from flask import Blueprint, flash, redirect, render_template, url_for
from flask_login import current_user, login_required

from app.database import get_db_connection
from app.forms import CSRFOnlyForm, ReminderForm

reminders_bp = Blueprint("reminders", __name__)


@reminders_bp.route("/")
@reminders_bp.route("/index")
@login_required
def index():
    connection = get_db_connection()

    reminders = connection.execute(
        """
        SELECT *
        FROM reminders
        WHERE completed = 0 AND user_id = ?
        ORDER BY date, time
        """,
        (current_user.id,),
    ).fetchall()

    completed_reminders = connection.execute(
        """
        SELECT *
        FROM reminders
        WHERE completed = 1 AND user_id = ?
        ORDER BY date, time
        """,
        (current_user.id,),
    ).fetchall()

    connection.close()

    category_count = {
        "self": 0,
        "work": 0,
        "birthdays": 0,
        "events": 0,
    }

    for reminder in reminders:
        category = reminder["category"]
        if category in category_count:
            category_count[category] += 1

    total_reminders = len(reminders)
    reminder_form = ReminderForm()
    csrf_form = CSRFOnlyForm()

    return render_template(
        "index.html",
        reminders=reminders,
        category_count=category_count,
        total_reminders=total_reminders,
        completed_reminders=completed_reminders,
        reminder_form=reminder_form,
        csrf_form=csrf_form,
    )


@reminders_bp.route("/add", methods=["POST"])
@login_required
def add_reminder():
    form = ReminderForm()
    if form.validate_on_submit():
        connection = get_db_connection()
        connection.execute(
            """
            INSERT INTO reminders (user_id, text, date, time, category)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                current_user.id,
                form.reminder.data,
                form.date.data.isoformat(),
                form.time.data.strftime("%H:%M"),
                form.category.data,
            ),
        )
        connection.commit()
        connection.close()
    else:
        flash("Could not add reminder. Please check the form.", "error")

    return redirect(url_for("reminders.index"))


@reminders_bp.route("/complete/<int:reminder_id>", methods=["POST"])
@login_required
def complete_reminder(reminder_id):
    form = CSRFOnlyForm()
    if form.validate_on_submit():
        connection = get_db_connection()
        connection.execute(
            """
            UPDATE reminders
            SET completed = 1
            WHERE id = ? AND user_id = ?
            """,
            (reminder_id, current_user.id),
        )
        connection.commit()
        connection.close()

    return redirect(url_for("reminders.index"))


@reminders_bp.route("/delete/<int:reminder_id>", methods=["POST"])
@login_required
def delete_reminder(reminder_id):
    form = CSRFOnlyForm()
    if form.validate_on_submit():
        connection = get_db_connection()
        connection.execute(
            """
            DELETE FROM reminders
            WHERE id = ? AND user_id = ?
            """,
            (reminder_id, current_user.id),
        )
        connection.commit()
        connection.close()

    return redirect(url_for("reminders.index"))
