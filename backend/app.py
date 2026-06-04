from flask import Flask, request, jsonify, render_template, redirect, session
from flask_cors import CORS
import sqlite3
from datetime import datetime

app = Flask(__name__)
app.secret_key = "notes_secret"

CORS(app)

def init_db():
    conn = sqlite3.connect("notes.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

init_db()


@app.route("/")
def home():
    return redirect("/signup")


@app.route("/signup")
def signup():
    return render_template("signup.html")


@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    return render_template("index.html")


@app.route("/register", methods=["POST"])
def register():

    data = request.get_json()

    conn = sqlite3.connect("notes.db")
    cursor = conn.cursor()

    try:

        cursor.execute(
            "INSERT INTO users(username,password) VALUES (?,?)",
            (data["username"], data["password"])
        )

        conn.commit()

        return jsonify({
            "success": True
        })

    except:

        return jsonify({
            "success": False
        })

    finally:

        conn.close()


@app.route("/login_user", methods=["POST"])
def login_user():

    data = request.get_json()

    conn = sqlite3.connect("notes.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (data["username"], data["password"])
    )

    user = cursor.fetchone()

    conn.close()

    if user:

        session["user"] = data["username"]

        return jsonify({
            "success": True
        })

    return jsonify({
        "success": False
    })


@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/signup")


@app.route("/add_note", methods=["POST"])
def add_note():

    data = request.get_json()

    content = data["content"]

    created_at = datetime.now().strftime(
        "%d-%m-%Y %I:%M %p"
    )

    conn = sqlite3.connect("notes.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO notes(content, created_at) VALUES (?, ?)",
        (content, created_at)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Note Saved Successfully"
    })


@app.route("/get_notes", methods=["GET"])
def get_notes():

    conn = sqlite3.connect("notes.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM notes ORDER BY id DESC"
    )

    rows = cursor.fetchall()

    conn.close()

    notes = []

    for row in rows:

        notes.append({
            "id": row[0],
            "content": row[1],
            "created_at": row[2]
        })

    return jsonify(notes)


@app.route("/delete_note/<int:note_id>", methods=["DELETE"])
def delete_note(note_id):

    conn = sqlite3.connect("notes.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM notes WHERE id=?",
        (note_id,)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Note Deleted"
    })


@app.route("/update_note/<int:note_id>", methods=["PUT"])
def update_note(note_id):

    data = request.get_json()

    conn = sqlite3.connect("notes.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE notes SET content=? WHERE id=?",
        (data["content"], note_id)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Note Updated"
    })


if __name__ == "__main__":
    app.run(debug=True)