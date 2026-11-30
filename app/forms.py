from flask_wtf import FlaskForm
from wtforms import (
    DateField,
    PasswordField,
    SelectField,
    StringField,
    SubmitField,
    TimeField,
)
from wtforms.validators import DataRequired, Email, EqualTo, Length


class RegistrationForm(FlaskForm):
    display_name = StringField(
        "Display name",
        validators=[DataRequired(), Length(min=1, max=80)],
    )
    email = StringField(
        "Email",
        validators=[DataRequired(), Email(), Length(max=255)],
    )
    password = PasswordField(
        "Password",
        validators=[DataRequired(), Length(min=8, max=128)],
    )
    confirm_password = PasswordField(
        "Confirm password",
        validators=[
            DataRequired(),
            EqualTo("password", message="Passwords must match."),
        ],
    )
    submit = SubmitField("Create account")


class LoginForm(FlaskForm):
    email = StringField(
        "Email",
        validators=[DataRequired(), Email(), Length(max=255)],
    )
    password = PasswordField(
        "Password",
        validators=[DataRequired()],
    )
    submit = SubmitField("Sign in")


class ReminderForm(FlaskForm):
    reminder = StringField(
        "Reminder",
        validators=[DataRequired(), Length(min=1, max=200)],
    )
    date = DateField("Date", validators=[DataRequired()])
    time = TimeField("Time", validators=[DataRequired()])
    category = SelectField(
        "Category",
        choices=[
            ("self", "Self"),
            ("work", "Work"),
            ("birthdays", "Birthdays"),
            ("events", "Events"),
        ],
        validators=[DataRequired()],
    )
    submit = SubmitField("Add Reminder")


class CSRFOnlyForm(FlaskForm):
    """Empty form used so complete/delete/logout POSTs still get CSRF tokens."""
    submit = SubmitField("Submit")
