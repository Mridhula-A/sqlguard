
from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

DATABASE = "lab_database.db"


def initialize_lab():
    with sqlite3.connect(DATABASE) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY,
                category TEXT NOT NULL,
                name TEXT NOT NULL
            )
        """)

        connection.execute("""
            INSERT OR IGNORE INTO products
            (id, category, name)
            VALUES
            (1, 'books', 'Python Security'),
            (2, 'electronics', 'Laptop'),
            (3, 'books', 'Cybersecurity Basics')
        """)


@app.get("/")
def home():
    return jsonify({
        "application": "SQLGUARD Local Practice Lab",
        "status": "running",
        "endpoint": "/search"
    })


@app.get("/search")
def search():

    product_id = request.args.get("id", "1")
    category = request.args.get("category", "books")

    # Intentionally vulnerable query for local education.
    # Never use this pattern in a real application.
    query = (
        "SELECT id, category, name FROM products "
        f"WHERE id = '{product_id}' "
        f"AND category = '{category}'"
    )

    try:
        with sqlite3.connect(DATABASE) as connection:
            connection.row_factory = sqlite3.Row
            results = connection.execute(query).fetchall()

        return jsonify({
            "count": len(results),
            "results": [dict(row) for row in results]
        })

    except sqlite3.Error:
        return jsonify({
            "error": "Database query failed"
        }), 400


if __name__ == "__main__":
    initialize_lab()

    app.run(
        host="127.0.0.1",
        port=8080,
        debug=False
    )
