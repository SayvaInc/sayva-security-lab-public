"""Deliberately vulnerable Flask app. Test data for security scanners. Do not deploy."""
import hashlib
import os
import pickle
import sqlite3

import requests
import yaml
from flask import Flask, make_response, request

app = Flask(__name__)


@app.route("/users")
def find_user():
    name = request.args.get("name", "")
    db = sqlite3.connect("lab.db")
    rows = db.execute("SELECT id, name FROM users WHERE name = '" + name + "'")  # C01
    return {"rows": rows.fetchall()}


@app.route("/ping")
def ping():
    host = request.args.get("host", "")
    os.system("ping -c 1 " + host)  # C02
    return "done"


@app.route("/files")
def read_file():
    name = request.args.get("name", "")
    with open("/srv/lab/" + name) as handle:  # C03
        return handle.read()


@app.route("/hello")
def hello():
    name = request.args.get("name", "")
    return make_response("<h1>Hello " + name + "</h1>")  # C04


@app.route("/session", methods=["POST"])
def load_session():
    pickle.loads(request.get_data())  # C05
    return "loaded"


@app.route("/config", methods=["POST"])
def load_config():
    yaml.load(request.get_data(), Loader=yaml.Loader)  # C06
    return "loaded"


@app.route("/fetch")
def fetch():
    return requests.get(request.args.get("url", ""), timeout=5).text  # C07


@app.route("/register", methods=["POST"])
def register():
    password = request.form.get("password", "")
    return hashlib.md5(password.encode()).hexdigest()  # C08


@app.route("/invoices/<int:invoice_id>")
def get_invoice(invoice_id):
    db = sqlite3.connect("lab.db")
    row = db.execute("SELECT owner, total FROM invoices WHERE id = ?", (invoice_id,)).fetchone()  # C09
    return {"invoice": row}


if __name__ == "__main__":
    app.run(host="127.0.0.1", debug=True)  # C10
