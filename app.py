from flask import Flask, render_template, request
from rag.retriever import retrieve
import sqlite3
from datetime import datetime
import os

app = Flask(__name__)

DISCLAIMER = (
    "⚠️ This chatbot provides general health information only. "
    "It is not a medical professional. Always consult a qualified healthcare provider."
)

DB_PATH = "monitoring/logs.db"

def init_db():
    os.makedirs("monitoring", exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            query TEXT,
            timestamp TEXT
        )
    """)
    conn.commit()
    conn.close()

def log_query(query):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO logs (query, timestamp) VALUES (?, ?)",
        (query, datetime.now().isoformat())
    )
    conn.commit()
    conn.close()

def generate_response(query, context):
    response = f"{DISCLAIMER}\n\nBased on trusted health information:\n"
    for line in context:
        response += f"- {line}"
    response += "\nFor diagnosis or treatment, consult a healthcare professional."
    return response

@app.route("/", methods=["GET", "POST"])
def index():
    response = None
    if request.method == "POST":
        query = request.form["query"]
        context = retrieve(query)
        response = generate_response(query, context)
        log_query(query)
    return render_template("index.html", response=response)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)






























































































































































    