# Customer demo: 25 minutes

Prerequisites: an authorized, access-controlled demo repository, eligible
GitHub security features, and a completed scan of the relevant branch.
Use synthetic data and a trusted local machine. This lab contains exploitable
routes: never publish the running application or enter sensitive data. If a
feature, scan, or permission is unavailable, show the source and explain the
expected result rather than claiming an alert.

## Before the session

1. Follow [local setup](../README.md); keep the server bound to localhost.
2. With authorized repository administrator approval, enable the GitHub
   features in the README. A local branch alone is not scanned: use an eligible
   PR or protected/default branch, or an authorized advanced setup. Wait for
   analysis and dependency ingestion; check the actual run and alerts.
3. For a personal public repository, use the synthetic Stripe webhook signing
   secret in [`scanning_secrets`](../scanning_secrets). It targets GitHub's
   built-in [`stripe_webhook_signing_secret` provider pattern](https://docs.github.com/en/code-security/reference/secret-security/supported-secret-scanning-patterns#supported-provider-patterns).
   No custom or generic pattern is required. GitHub lists this pattern for
   user alerts, not push protection. After the fixture is pushed, check for
   an actual alert before presenting it; synthetic matches are not guaranteed.
   For an eligible organization repository, the separate custom-pattern demo
   uses the synthetic marker in [`demo/sample_secrets.txt`](../demo/sample_secrets.txt).
   Define the pattern
   `GHAS_DEMO_TOKEN_[A-Z0-9]{12}` in the repository's **Settings > Code
   security and analysis > Secret scanning > Custom patterns** (or the
   corresponding organization settings), run a dry run, review matches, and
   publish the pattern. UI labels may differ. Custom patterns require
   appropriate licensing, administrator permissions, and configuration.
4. Leave the separate push-protection test file or branch uncommitted until
   the live demo. Do not copy real credentials, keys, or access tokens.

## 0-5 min: context and local UI

Open the localhost directory and search for `Avery`. Show the fictional result
and point out the four intentionally unsafe inputs. Explain that localhost is
not isolation from other local users; the debug example is opt-in. Avoid
executing arbitrary commands or accessing real files.

## 5-13 min: code scanning

Open **Security > Code scanning**, select the analyzed branch or PR, and inspect
the actual alert list and workflow status. If results exist, open a relevant
alert and follow the source-to-sink path in `app.py`. Contrast request input
with the SQL, HTML, shell, and file sinks. Explain that debug configuration may
or may not be detected. Do not represent an absent or pending finding as found.
Discuss the safe alternatives in [REMEDIATION.md](REMEDIATION.md) without
changing the demo branch.

## 13-18 min: dependency risk

Open **Security > Dependabot**, filter for Werkzeug, and inspect any actual
alert. Compare the pinned version and
[GHSA-hrfv-mqp8-q5rw](https://github.com/advisories/GHSA-hrfv-mqp8-q5rw).
Explain that package presence and runtime exploitability are distinct, and that
the weekly configuration is only a template until placed in the repository
root on its default branch. Do not merge an update before the demo ends.

## 18-23 min: secret scanning and push protection

Open **Security > Secret scanning** and show any actual provider or custom-pattern alert,
including its synthetic nature. Explain dry runs, publishing, licensing, and
ownership of remediation. For a live push-protection test, use a separate
uncommitted, ignored `demo/push_protection_test.txt` or a separate disposable
branch containing only a new synthetic marker matching the pattern. An
authorized presenter may, at demo time, deliberately commit the test on that
separate branch and attempt a push in a suitable isolated repository after
ensuring no unrelated changes are included. If blocked, **do not bypass the
block**; the test commit remains local. The existing marker is not a real
credential and should not be treated as an actual leak.

## 23-25 min: wrap-up

Summarize actual findings versus expected coverage. Walk through the separate
remediation plan, including upgrading the dependency only after the demo.
Stop the local server.

## Troubleshooting

- **No CodeQL results:** Confirm Python is detected, default setup is enabled,
  the branch/PR is eligible, and the run completed. Check query suite and
  permissions; do not assume every example will alert.
- **No Dependabot alert:** Check dependency graph, alerts, manifest ingestion,
  selected branch, and advisory matching. Wait for processing. The nested
  Dependabot file is only a template; it does not activate weekly checks.
- **No custom secret result or push block:** Check licensing, repository and
  organization permissions, published pattern, scan completion, supported push
  protection configuration, and the exact 12-character suffix. A dry run is
  not the same as publishing; an ignored uncommitted file is not scanned by a
  GitHub push until deliberately included.
- **Local startup fails:** Install the pinned requirements in the isolated
  environment, run from the lab directory, check port 5057, and use the normal
  non-debug entry point. Do not expose the port to work around connectivity.
