from flask import Flask, jsonify, request
import sqlite3
import os
from datetime import datetime

app = Flask(__name__)
DB_PATH = "/data/health.db"


def init_db():
    # Ensure the /data directory exists
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            region TEXT,
            diagnostics TEXT,
            admission_date TEXT,
            status TEXT DEFAULT 'active'
        )
        """
    )
    # sample data (avoid crashing if row already exists)
    cursor.execute(
        "INSERT OR IGNORE INTO patients (id, name, age, region, diagnostics, admission_date, status) "
        "VALUES (1, 'john doe', 35, 'Douala', 'Malaria', '2021-01-29', 'active')"
    )
    conn.commit()
    conn.close()


def get_patient_count():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM patients")
    count = cursor.fetchone()[0]
    conn.close()
    return count


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "healthy", "patients": get_patient_count()})


@app.route("/patients", methods=["GET"])
def get_patients():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM patients ORDER BY admission_date DESC LIMIT 20"
    )
    patients = [
        {
            "id": r[0],
            "name": r[1],
            "age": r[2],
            "region": r[3],
            "diagnosis": r[4],
            "date": r[5],
            "status": r[6],
        }
        for r in cursor.fetchall()
    ]
    conn.close()
    return jsonify(patients)


@app.route("/patients", methods=["POST"])
def add_patient():
    # IMPORTANT: call the function, not just reference it
    data = request.get_json()

    if not data:
        return jsonify({"error": "Invalid JSON"}), 400

    required = ["name", "age", "region", "diagnosis"]
    if any(k not in data for k in required):
        return jsonify({"error": "Missing required fields"}), 400

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO patients (name, age, region, diagnostics, admission_date) "
        "VALUES (?, ?, ?, ?, ?)",
        (
            data["name"],
            data["age"],
            data["region"],
            data["diagnosis"],
            datetime.now().isoformat(),
        ),
    )
    conn.commit()
    conn.close()
    return jsonify({"message": "Patient added successfully"}), 201


@app.route("/stats", methods=["GET"])
def get_stats():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT region, COUNT(*) FROM patients GROUP BY region")
    stats = {r[0]: r[1] for r in cursor.fetchall()}
    conn.close()
    return jsonify(stats)


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000, debug=False)
