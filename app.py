from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

# ------------ Database Connection Function ------------
def connect_db():
    return sqlite3.connect("inventory.db")

# ------------ List Items ------------
@app.route("/list_items", methods=["GET"])
def list_items():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM items")
    items = cursor.fetchall()
    conn.close()
    return jsonify(items)

# ------------ Add Item ------------
@app.route("/add_item", methods=["POST"])
def add_item():
    data = request.get_json()
    name = data.get("name")
    quantity = data.get("quantity")

    if not name or not quantity:
        return jsonify({"error": "Name and quantity are required"}), 400

    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO items (name, quantity) VALUES (?, ?)", (name, quantity))
    conn.commit()
    conn.close()

    return jsonify({"message": "Item added successfully!"})

# ------------ Main Run Block ------------
if __name__ == "__main__":
    conn = connect_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            quantity INTEGER NOT NULL
        )
    """)
    conn.commit()
    conn.close()

    app.run(debug=True, port=5001)

