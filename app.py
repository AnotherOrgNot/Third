import os
import sqlite3
from flask import Flask, request

app = Flask(__name__)

@app.route("/user")
def get_user():
    name = request.args.get("name")
    conn = sqlite3.connect("db.sqlite")
    # SQL injection
    rows = conn.execute("SELECT * FROM users WHERE name = '%s'" % name).fetchall()
    return str(rows)

@app.route("/ping")
def ping():
    host = request.args.get("host")
    # Command injection
    os.system("ping -c 1 " + host)
    return "ok"

@app.route("/hello")
def hello():
    # Reflected XSS
    return "<h1>Hello " + request.args.get("name", "") + "</h1>"

if __name__ == "__main__":
    app.run(debug=True)  # Flask debug mode enabled
