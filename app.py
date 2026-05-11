from flask import Flask, render_template, request, redirect, flash
import sqlite3
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = "secret"

UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


def get_db():
    return sqlite3.connect("school.db")


# ✅ FIX 1: ADD HOME ROUTE (IMPORTANT!)
@app.route("/")
def home():
    return "Flask is running 🚀 - Go to /profile/1"


# PROFILE ROUTE
@app.route("/profile/<int:user_id>", methods=["GET", "POST"])
def profile(user_id):
    conn = get_db()
    cursor = conn.cursor()

    if request.method == "POST":
        display_name = request.form["display_name"]
        file = request.files.get("image")  # safer

        filename = None

        if file and file.filename != "":
            filename = secure_filename(file.filename)

            # ensure folder exists
            os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

            file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

        cursor.execute("""
            UPDATE users
            SET display_name = ?, image_filename = COALESCE(?, image_filename)
            WHERE id = ?
        """, (display_name, filename, user_id))

        conn.commit()
        flash("Profile updated successfully!")
        return redirect(f"/profile/{user_id}")

    cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()

    conn.close()

    return render_template("profile.html", user=user)


if __name__ == "__main__":
    app.run(debug=True)