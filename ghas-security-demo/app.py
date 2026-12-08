"""Deliberately vulnerable, local-only GHAS demonstration. Never deploy."""

import sqlite3
import subprocess
from contextlib import closing

from flask import Flask, request
from markupsafe import escape

app = Flask(__name__)


def customer_database():
    connection = sqlite3.connect(":memory:")
    connection.execute("CREATE TABLE customers (name TEXT, company TEXT)")
    connection.executemany(
        "INSERT INTO customers (name, company) VALUES (?, ?)",
        [
            ("Avery Example", "Fictional Acorn Ltd"),
            ("Jordan Sample", "Imaginary Birch Inc"),
            ("Morgan Demo", "Synthetic Cedar LLC"),
        ],
    )
    return connection


@app.get("/")
def index():
    return """
    <h1>Customer directory: intentionally vulnerable lab</h1>
    <p>Local synthetic data only. Do not deploy or enter sensitive data.</p>
    <form action="/customers"><label>Search customers
      <input name="name"></label><button>Search</button></form>
    <form action="/greeting"><label>Greeting
      <input name="name"></label><button>Show</button></form>
    <form action="/echo"><label>Command echo
      <input name="text"></label><button>Echo</button></form>
    <form action="/note"><label>Read path
      <input name="path" value="demo/sample_note.txt"></label><button>Read</button></form>
    """


@app.get("/customers")
def search_customers():
    # WARNING CWE-89: request.args is untrusted; concatenation reaches SQLite execute.
    name = request.args.get("name", "")
    query = "SELECT name, company FROM customers WHERE name LIKE '%" + name + "%'"
    with closing(customer_database()) as connection:
        rows = connection.execute(query).fetchall()
    items = "".join(f"<li>{escape(name)} - {escape(company)}</li>" for name, company in rows)
    return f"<h1>Customer results</h1><ul>{items}</ul><a href='/'>Back</a>"


@app.get("/greeting")
def reflected_greeting():
    # WARNING CWE-79: request.args is untrusted; the response renders it as HTML.
    name = request.args.get("name", "")
    return f"<h1>Hello, {name}</h1><a href='/'>Back</a>"


@app.get("/echo")
def shell_echo():
    # WARNING CWE-78: request.args is untrusted; subprocess.run executes it via a shell.
    text = request.args.get("text", "")
    result = subprocess.run(
        "echo " + text, shell=True, capture_output=True, text=True, check=True
    )
    return f"<pre>{escape(result.stdout)}</pre><a href='/'>Back</a>"


@app.get("/note")
def read_note():
    # WARNING CWE-22: request.args is untrusted; open reads the unrestricted path.
    path = request.args.get("path", "demo/sample_note.txt")
    with open(path, encoding="utf-8") as file:
        content = file.read()
    return f"<pre>{escape(content)}</pre><a href='/'>Back</a>"


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5057, debug=False)
