# Security

## Reporting a problem

Report a security problem privately through GitHub: on this repository's Security tab, choose "Report a vulnerability". Please do not open a public issue for it.

## What runs on every change

- CodeQL (GitHub's default setup) scans the JavaScript, Python and workflow files.
- OpenSSF Scorecard scores the repository's practices weekly and on each push to `main`; the score is the badge in the README.
- The `Checks` workflow runs gitleaks over the pushed commits and fails when a workflow uses an action that `.github/workflows/actions.lock` does not pin to a commit.

## What the site does to limit harm

`_headers` sends a content security policy that allows no inline script, along with the other security headers. The site has no accounts, no forms and no server code: it is static files on Cloudflare Pages.
