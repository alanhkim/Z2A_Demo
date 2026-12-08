# Separate remediation plan

Leave the initial demo intentionally vulnerable. Afterward, create a separately
authorized remediation branch, apply these changes, add negative regression
tests, run the tests and scans, and compare actual results. Do not assume that
fixing source findings resolves the dependency or custom marker.

## SQL injection: parameterize

Before (`search_customers`):

```python
query = "SELECT name, company FROM customers WHERE name LIKE '%" + name + "%'"
rows = connection.execute(query).fetchall()
```

After:

```python
rows = connection.execute(
    "SELECT name, company FROM customers WHERE name LIKE ?", ("%" + name + "%",)
).fetchall()
```

If literal substring matching is required, separately escape SQL LIKE wildcard
characters and specify an escape character. Parameters prevent SQL injection;
they do not automatically make `%` and `_` literal.

## Reflected XSS: escape HTML

Before (`reflected_greeting`):

```python
return f"<h1>Hello, {name}</h1>"
```

After:

```python
from markupsafe import escape
return f"<h1>Hello, {escape(name)}</h1>"
```

Alternatively use an autoescaping Flask HTML template and never mark untrusted
input safe. Context-specific encoding is still required outside HTML text.

## Command injection: avoid the shell

Before (`shell_echo`):

```python
result = subprocess.run("echo " + text, shell=True, capture_output=True, text=True, check=True)
```

After, perform the echo in Python instead:

```python
return f"<pre>{escape(text)}</pre>"
```

If a subprocess is genuinely required, use a fixed executable and argument
list with `shell=False`, validate arguments, and account for executable-specific
option injection.

## Path traversal: allowlist

Before (`read_note`):

```python
with open(request.args.get("path", "demo/sample_note.txt"), encoding="utf-8") as file:
    content = file.read()
```

After, accept a logical identifier, never an arbitrary path:

```python
from pathlib import Path
from flask import abort

notes = {"sample": Path(__file__).resolve().parent / "demo" / "sample_note.txt"}
note = notes.get(request.args.get("note", "sample"))
if note is None:
    abort(404)
content = note.read_text(encoding="utf-8")
```

Keep the allowlisted files and parent directory controlled by the application;
if untrusted users can alter them, address symlink and filesystem race risks.
Escape `content` when including it in HTML.

## Debug configuration and dependency

Before (`run_debug_lab`): `app.run(host="127.0.0.1", debug=True)`.
After: remove the debug example and use `debug=False`; do not expose the
development server. Debug must remain disabled in production configuration.

After the demo, update Werkzeug to a currently supported patched version
compatible with Flask, assess the rest of the dependency tree, and re-run
tests and actual security scans. Review and remove or retain the synthetic
marker according to the agreed demo lifecycle; it is not a real secret.
