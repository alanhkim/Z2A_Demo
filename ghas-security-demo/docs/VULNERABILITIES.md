# Vulnerability inventory

These are deliberately vulnerable examples, not evidence that a scanner has
reported an alert. CodeQL detection depends on enabled queries, source/sink
modeling, language detection, branch coverage, and analysis completion.

| Example | File and function | CWE | Expected feature | Detection caveat |
|---|---|---|---|---|
| SQLite query concatenation | `app.py`: `search_customers` | CWE-89 | Code scanning / CodeQL SQL injection | Depends on Python query suite and SQLite data-flow modeling. |
| Reflected unescaped HTML | `app.py`: `reflected_greeting` | CWE-79 | Code scanning / CodeQL reflected XSS | Raw Flask responses may be modeled differently by query versions. |
| User input in shell command | `app.py`: `shell_echo` | CWE-78 | Code scanning / CodeQL command injection | Platform, query suite and subprocess modeling matter. Even benign-looking text reaches the shell. |
| Unrestricted file read | `app.py`: `read_note` | CWE-22 | Code scanning / CodeQL path injection | An alert is not guaranteed for every query suite or file-read sink. |
| Debug mode enabled | `debug_lab.py`: `run_debug_lab` | CWE-489 | Code scanning / CodeQL debug configuration, if available | Static debug-mode detection varies; it is configuration, not request-to-sink taint flow. The standard entry point has debug disabled. |
| Intentionally vulnerable dependency | `requirements.txt`: `Werkzeug==2.3.7` | CWE-400 | Dependabot alert | Requires dependency graph/alerts and an eligible branch; manifest ingestion and advisory matching may be delayed. No alert is guaranteed. |
| Synthetic custom-pattern marker | `demo/sample_secrets.txt` | N/A | Secret scanning custom pattern | Requires a published custom pattern, licensing, repository eligibility, and a completed scan; not a provider credential. |

## Verified dependency advisory

- Package/version: Werkzeug **2.3.7**, compatible with the pinned Flask 2.3.3.
- Advisory: [GHSA-hrfv-mqp8-q5rw](https://github.com/advisories/GHSA-hrfv-mqp8-q5rw), multipart parsing resource exhaustion.
- Affected range includes `>=2.0.0rc1, <2.3.8`; the first fixed release on
  that line is **2.3.8**. The advisory also lists the separate affected 3.0.0
  line, fixed in 3.0.1.
- This lab does not need a multipart upload route to illustrate a dependency
  alert; applicability and exploitability of a particular app are separate
  from dependency presence.
- Do not upgrade the pin before the demo. Afterward, review current advisories
  and choose a supported patched version; 2.3.8 is the advisory's first fix,
  not a claim that it fixes every known issue.

## Scope and evidence

The local Python tests check behavior, not GitHub detection. Inspect actual
repository alerts and workflow status before claiming results. The lab is not
a CodeQL query coverage benchmark; report missing findings honestly.
