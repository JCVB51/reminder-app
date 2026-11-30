from flask import Blueprint, flash, redirect, render_template, url_for
from flask_login import current_user, login_required, login_user, logout_user

from app.forms import CSRFOnlyForm, LoginForm, RegistrationForm
from app.models import User

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("reminders.index"))

    form = RegistrationForm()
    if form.validate_on_submit():
        email = User.normalize_email(form.email.data)
        if User.get_by_email(email) is not None:
            flash("An account with that email already exists.", "error")
        else:
            user = User.create(
                display_name=form.display_name.data,
                email=email,
                password=form.password.data,
            )
            login_user(user)
            flash("Welcome! Your account is ready.", "success")
            return redirect(url_for("reminders.index"))

    return render_template("register.html", form=form)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("reminders.index"))

    form = LoginForm()
    if form.validate_on_submit():
        user = User.get_by_email(form.email.data)
        # Same message for bad email or bad password so we do not tip off attackers.
        if user is None or not user.check_password(form.password.data):
            flash("Invalid email or password.", "error")
        else:
            login_user(user)
            flash(f"Signed in as {user.display_name}.", "success")
            return redirect(url_for("reminders.index"))

    return render_template("login.html", form=form)


@auth_bp.route("/logout", methods=["POST"])
@login_required
def logout():
    form = CSRFOnlyForm()
    if form.validate_on_submit():
        logout_user()
        flash("You have signed out.", "success")
    return redirect(url_for("auth.login"))
