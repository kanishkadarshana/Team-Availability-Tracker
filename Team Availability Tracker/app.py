
from flask import Flask, render_template, jsonify, request
import sqlite3

app = Flask(__name__)

DATABASE = "members.db"


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            role TEXT NOT NULL,
            available BOOLEAN NOT NULL DEFAULT 0
        )
    """)

    count = conn.execute(
        "SELECT COUNT(*) FROM members"
    ).fetchone()[0]

    if count == 0:
        members = [
            ("Arun", "Frontend Developer", 1),
            ("Priya", "Backend Developer", 1),
            ("Kavin", "UI Designer", 0),
            ("Divya", "Python Developer", 1),
            ("Rahul", "Tester", 0),
            ("Meena", "Data Analyst", 1)
        ]

        conn.executemany(
            "INSERT INTO members (name, role, available) VALUES (?, ?, ?)",
            members
        )

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/members", methods=["GET"])
def get_members():
    conn = get_db_connection()

    members = conn.execute(
        "SELECT * FROM members"
    ).fetchall()

    conn.close()

    return jsonify([
        {
            "id": member["id"],
            "name": member["name"],
            "role": member["role"],
            "available": bool(member["available"])
        }
        for member in members
    ])


@app.route("/members/<int:member_id>", methods=["PATCH"])
def update_member(member_id):
    data = request.get_json()

    if not data or "available" not in data:
        return jsonify({"error": "Availability is required"}), 400

    if not isinstance(data["available"], bool):
        return jsonify({"error": "Availability must be true or false"}), 400

    conn = get_db_connection()

    member = conn.execute(
        "SELECT * FROM members WHERE id = ?",
        (member_id,)
    ).fetchone()

    if member is None:
        conn.close()
        return jsonify({"error": "Member not found"}), 404

    conn.execute(
        "UPDATE members SET available = ? WHERE id = ?",
        (int(data["available"]), member_id)
    )

    conn.commit()

    updated_member = conn.execute(
        "SELECT * FROM members WHERE id = ?",
        (member_id,)
    ).fetchone()

    conn.close()

    return jsonify({
        "id": updated_member["id"],
        "name": updated_member["name"],
        "role": updated_member["role"],
        "available": bool(updated_member["available"])
    })


if __name__ == "__main__":
    create_table()
    app.run(debug=True)
