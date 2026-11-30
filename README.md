# Reminder App

A small reminder web app built with Flask, HTML, CSS, and SQLite.

## Current features

- Create an account, sign in, and sign out
- Add reminders with a date, time, and category
- View upcoming and completed reminders for your account only
- Mark reminders as complete
- Delete reminders

## Technology

- Python and Flask (application factory + blueprints)
- Jinja templates, HTML, and CSS
- SQLite for local data (`instance/reminders.db`)
- Flask-Login for signed-in sessions
- Flask-WTF for form CSRF protection
- Werkzeug password hashing (no plaintext passwords)

## First-time setup on Linux

From the project folder, run:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
python3 -c "import secrets; print(secrets.token_hex(32))"
```

Paste the printed value into `.env` as `SECRET_KEY=...` (keep `.env` private; Git ignores it).

## Run locally

```bash
source .venv/bin/activate
python run.py
```

Open the local address printed in the terminal. You will be asked to create an account or sign in before viewing reminders. Stop the app with Ctrl+C.

## Notes

- Account data lives in `instance/reminders.db` (created automatically).
- Older root-level database files are left alone and are not used by the app.
- `.env`, `instance/`, and `*.db` files stay out of Git.
