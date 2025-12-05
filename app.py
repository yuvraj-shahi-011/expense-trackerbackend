
from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
import os

app = Flask(__name__)
CORS(app)

DB_PATH = "expenses.db"

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            description TEXT NOT NULL,
            category TEXT NOT NULL,
            amount REAL NOT NULL
        )
    """)
    conn.commit()
    conn.close()

@app.before_first_request
def setup():
    init_db()

@app.get("/api/expenses")
def get_expenses():
    conn = get_db()
    cur = conn.execute("SELECT id, date, description, category, amount FROM expenses ORDER BY id DESC")
    rows = cur.fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])

@app.post("/api/expenses")
def create_expense():
    data = request.get_json()
    date = data.get("date")
    description = data.get("description")
    category = data.get("category")
    amount = data.get("amount")

    if not (date and description and category and amount):
        return jsonify({"error": "Missing fields"}), 400

    conn = get_db()
    cur = conn.execute(
        "INSERT INTO expenses (date, description, category, amount) VALUES (?, ?, ?, ?)",
        (date, description, category, amount)
    )
    conn.commit()
    new_id = cur.lastrowid
    conn.close()

    return jsonify({
        "id": new_id,
        "date": date,
        "description": description,
        "category": category,
        "amount": amount
    }), 201

@app.put("/api/expenses/<int:expense_id>")
def update_expense(expense_id):
    data = request.get_json()
    date = data.get("date")
    description = data.get("description")
    category = data.get("category")
    amount = data.get("amount")

    conn = get_db()
    conn.execute(
        "UPDATE expenses SET date = ?, description = ?, category = ?, amount = ? WHERE id = ?",
        (date, description, category, amount, expense_id)
    )
    conn.commit()
    conn.close()
    return jsonify({"message": "Updated"})

@app.delete("/api/expenses/<int:expense_id>")
def delete_expense(expense_id):
    conn = get_db()
    conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()
    conn.close()
    return jsonify({"message": "Deleted"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
