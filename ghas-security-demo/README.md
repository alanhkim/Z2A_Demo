# GitHub Advanced Security: intentionally vulnerable local lab

**WARNING: This directory contains exploitable code and an intentionally vulnerable
dependency.** Use only synthetic data on a trusted, isolated machine. Other local
users or processes may be able to access the application or its debug console.
Never deploy it, expose it publicly, forward its port, use containers with
published ports, or enter credentials or real customer data. Stop it after use.
The normal entry point binds to `127.0.0.1:5057` with debug off. The optional
debug example is especially dangerous; do not run it on a shared machine.
These safeguards do not prevent someone from separately serving the Flask object
with a different host or server.

## Prerequisites and local setup

Python 3.10 or later, pip, and an isolated virtual environment. From this
directory, on Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python -m unittest discover -s tests -v
.\.venv\Scripts\python app.py
```

Visit `http://127.0.0.1:5057/`, then stop with Ctrl+C. On macOS/Linux, replace
`.\.venv\Scripts\python` with `.venv/bin/python`. Run from this directory so
the sample note's relative path resolves. The directory uses an in-memory
SQLite database rebuilt from three fictional records for each search.

Optional **on a trusted, non-shared machine only**, after stopping the normal
server: `.\.venv\Scripts\python debug_lab.py` (or `.venv/bin/python debug_lab.py`
on macOS/Linux). This deliberately enables Flask's interactive debugger. Stop
it immediately after the example.

## GitHub setup: manual, subject to authorization

Nothing in this lab enables features, pushes code, or changes repository
settings. Use an appropriately licensed, access-controlled demo repository and
obtain authorization before copying or pushing code or changing settings.
Feature availability, permissions, organization policy, and billing vary; for
private repositories, Code Security and Secret Protection may require separate
licenses. Repository administrators typically configure these under **Settings >
Code security and analysis** (the exact UI can change):

1. Enable GitHub Code Security, then choose **Code scanning > Set up > Default**
   and confirm Python is selected. Review the configuration before enabling.
   Default setup ordinarily scans pushes to the default or protected branches
   and pull requests targeting them; simply creating this local branch does not
   trigger a scan. A supported PR, protected branch, or separately authorized
   advanced setup is needed to analyze this branch. See
   [setup types](https://docs.github.com/en/code-security/concepts/code-scanning/setup-types).
2. Enable the dependency graph and Dependabot alerts. Dependabot alerts and
   scheduled version updates are distinct. See
   [configuring alerts](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/configure-dependabot-alerts).
3. Enable GitHub Secret Protection and secret scanning, then configure the
   custom pattern in [the demo script](docs/DEMO_SCRIPT.md). Custom patterns
   require appropriate licensing, permissions, and configuration. See
   [custom patterns](https://docs.github.com/en/code-security/secret-scanning/using-advanced-secret-scanning-and-push-protection-features/defining-custom-patterns-for-secret-scanning).
4. Enable push protection where available, including for the custom pattern if
   supported by the selected configuration. Test only with a separate,
   uncommitted synthetic file or branch at the live demo; do not bypass a
   blocked push. See
   [push protection](https://docs.github.com/en/code-security/secret-scanning/introduction/about-push-protection).

### Dependabot configuration boundary

[.github/dependabot.yml](.github/dependabot.yml) is a **template**, not an
active configuration at this location. GitHub only reads
`.github/dependabot.yml` from the repository root on the default branch. The
template specifies weekly pip version-update checks for `/ghas-security-demo`.
If separately authorized, merge
its update entry into the root configuration on the default branch rather
than replacing existing entries. This lab intentionally does not modify that
file. Dependabot may open update PRs; do not merge them or enable auto-merge
before the demo. Security-update PRs are a separate repository setting.
Dependabot alerts can still appear without automatic update PRs.

See [vulnerability inventory](docs/VULNERABILITIES.md),
[demo script](docs/DEMO_SCRIPT.md), and
[separate remediation plan](docs/REMEDIATION.md). Findings are expected, not
asserted: no GitHub scan has been run or verified by this lab.
