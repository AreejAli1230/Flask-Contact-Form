
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def create_table():
    con = sqlite3.connect("contact.db")
    con.execute("""
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            message TEXT
        )
    """)
    con.commit()
    con.close()

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        message = request.form["message"]

        con = sqlite3.connect("contact.db")
        con.execute(
            "INSERT INTO contacts (name, email, message) VALUES (?, ?, ?)",
            (name, email, message)
        )
        con.commit()
        con.close()

        return "Your message has been saved!"

    return render_template("index.html")

@app.route("/messages")
def messages():
    con = sqlite3.connect("contact.db")
    data = con.execute("SELECT * FROM contacts").fetchall()
    con.close()

    return render_template("messages.html", contacts=data)

if __name__ == "__main__":
    create_table()
    app.run(debug=True)
