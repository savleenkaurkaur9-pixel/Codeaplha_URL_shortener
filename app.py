from flask import Flask, render_template, request, redirect, url_for, flash
from urllib.parse import urlsplit
from pathlib import Path
import sqlite3
import secrets
import string

app = Flask(__name__)
app.secret_key = "change-this-development-secret-key"

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "urls.db"


def get_db_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    with get_db_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS urls (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                short_code TEXT NOT NULL UNIQUE,
                original_url TEXT NOT NULL
            )
        """)


def is_valid_url(value):
    try:
        parsed = urlsplit(value.strip())
        return (parsed.scheme in ("http", "https")
                and bool(parsed.hostname)
                and "." in parsed.hostname)
    except ValueError:
        return False


def generate_short_code():
    characters = string.ascii_letters + string.digits
    return "".join(secrets.choice(characters) for _ in range(6))


@app.route("/", methods=["GET", "POST"])
def home():
    short_url = None
    original_url = ""

    if request.method == "POST":
        original_url = request.form.get("url", "").strip()

        if not original_url:
            flash("Please enter a URL.", "error")
        elif not is_valid_url(original_url):
            flash("Enter a valid URL beginning with http:// or https://.", "error")
        else:
            with get_db_connection() as connection:
                short_code = generate_short_code()
                while connection.execute(
                    "SELECT id FROM urls WHERE short_code = ?", (short_code,)
                ).fetchone():
                    short_code = generate_short_code()

                connection.execute(
                    "INSERT INTO urls (short_code, original_url) VALUES (?, ?)",
                    (short_code, original_url)
                )

            short_url = request.host_url.rstrip("/") + "/" + short_code
            flash("Your short link is ready!", "success")

    return render_template("index.html", short_url=short_url,
                           original_url=original_url)


@app.route("/<short_code>")
def redirect_url(short_code):
    with get_db_connection() as connection:
        row = connection.execute(
            "SELECT original_url FROM urls WHERE short_code = ?", (short_code,)
        ).fetchone()

    if row is None:
        return render_template("not_found.html"), 404

    return redirect(row["original_url"])


@app.route("/history")
def history():
    with get_db_connection() as connection:
        urls = connection.execute(
            "SELECT id, short_code, original_url FROM urls ORDER BY id DESC"
        ).fetchall()
    return render_template("history.html", urls=urls)


@app.route("/delete/<short_code>", methods=["POST"])
def delete_url(short_code):
    with get_db_connection() as connection:
        connection.execute("DELETE FROM urls WHERE short_code = ?", (short_code,))
    flash("The shortened URL was deleted.", "success")
    return redirect(url_for("history"))


if __name__ == "__main__":
    create_table()
    app.run(debug=True)
