"""Safe versions of some flaws in server.py. An alert on this file is a false alarm."""
import sqlite3
import subprocess

import yaml
from flask import Flask, request
from markupsafe import escape

app = Flask(__name__)


@app.route("/safe/users")
def find_user():
    name = request.args.get("name", "")
    db = sqlite3.connect("lab.db")
    rows = db.execute("SELECT id, name FROM users WHERE name = ?", (name,))  # N01
    return {"rows": rows.fetchall()}


@app.route("/safe/ping")
def ping():
    targets = {"local": "127.0.0.1"}
    host = targets.get(request.args.get("host", ""), "127.0.0.1")
    subprocess.run(["ping", "-c", "1", host], check=False)  # N02
    return "done"


@app.route("/safe/hello")
def hello():
    return "<h1>Hello " + str(escape(request.args.get("name", ""))) + "</h1>"  # N03


@app.route("/safe/config", methods=["POST"])
def load_config():
    yaml.safe_load(request.get_data())  # N04
    return "loaded"
