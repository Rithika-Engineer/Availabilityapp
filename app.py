from flask import Flask, jsonify, request
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

DATABASE = "database.db"


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            available INTEGER NOT NULL DEFAULT 0
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM users")
    count = cursor.fetchone()[0]

    if count == 0:
        cursor.execute("INSERT INTO users (name, available) VALUES (?, ?)", ("Rithika", 1))
        cursor.execute("INSERT INTO users (name, available) VALUES (?, ?)", ("John", 0))
        cursor.execute("INSERT INTO users (name, available) VALUES (?, ?)", ("Priya", 1))

    conn.commit()
    conn.close()


init_db()


@app.route("/users", methods=["GET"])
def get_users():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, available FROM users ORDER BY id ASC")
    rows = cursor.fetchall()
    conn.close()

    users = []
    for row in rows:
        users.append({
            "id": row["id"],
            "name": row["name"],
            "available": bool(row["available"])
        })

    return jsonify(users), 200


@app.route("/users/<int:user_id>/toggle", methods=["PUT"])
def toggle_user(user_id):
    data = request.get_json()

    if not data or "available" not in data:
        return jsonify({"message": "available value is required"}), 400

    available = 1 if data["available"] else 0

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET available = ? WHERE id = ?", (available, user_id))
    conn.commit()
    conn.close()

    return jsonify({"message": "Availability updated successfully"}), 200


if __name__ == "__main__":
    app.run(debug=True)