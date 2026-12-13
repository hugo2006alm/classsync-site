# ClassSync website

Static marketing + documentation site for ClassSync. It intentionally uses plain HTML/CSS/JS so it can be hosted for free on GitHub Pages, Cloudflare Pages or any static host without a build step.

Primary URL: `https://classsync.hugoalmeida.tech/`

Fallback GitHub Pages URL: `https://hugo2006alm.github.io/classsync-site/`

Product source: `https://github.com/hugo2006alm/classsync`

License: [MIT](LICENSE), copyright 2026 Hugo Almeida. Copies and substantial
portions must retain the copyright and license notice. See [CONTRIBUTING.md](CONTRIBUTING.md)
for contributions and [SECURITY.md](SECURITY.md) for private security reports.

Public releases: `https://github.com/hugo2006alm/classsync/releases`

The website repository only contains the static site. The Flutter client, Cloudflare relay, migrations, tests and technical documentation live in the main public ClassSync repository linked above.

## Structure

- `index.html` — product homepage
- `docs/index.html` — documentation hub
- `docs/setup/index.html` — first-run setup and credential guide
- `docs/self-host/index.html` — Cloudflare Worker + D1 relay setup
- `changelog/index.html` — user-facing changes and release links
- `assets/styles.css` — design system matching the Flutter app
- `assets/screenshots/README.md` — exact screenshot capture list
- `CNAME` — GitHub Pages custom domain (`classsync.hugoalmeida.tech`)
- `.nojekyll` — publish the static files directly without a Jekyll build
- `.github/workflows/pages.yml` — optional GitHub Actions deployment path
- `.github/workflows/site-check.yml` — local-link and JavaScript checks for pull requests

## Design

The site mirrors the Flutter theme:

- Fraunces headings
- Manrope body text
- paper `#F6F1E7`
- teal `#24534F`
- coral `#C85E42`
- large rounded cards and controls
- matching dark mode through `prefers-color-scheme`

Fonts are loaded from Google Fonts; no font binaries are committed.

## Local preview

Any static server works, for example:

```bash
python -m http.server 8080
```

Then open `http://localhost:8080`.

## Custom domain

GitHub Pages is configured to serve the site at `classsync.hugoalmeida.tech` through the repository `CNAME` file. DNS should expose a `CNAME` record named `classsync` pointing to `hugo2006alm.github.io`.

The site keeps its internal links relative, so changing the custom domain later does not require rewriting navigation or documentation links.

## GitHub Pages source

For direct static publishing from the repository, open **Settings → Pages** and select:

- **Source:** `Deploy from a branch`
- **Branch:** `main`
- **Folder:** `/ (root)`

Then save. The repository contains `.nojekyll`, so Pages serves static files without a Jekyll build. GitHub may still show an automatic `pages build and deployment` run for branch publishing.

## Custom GitHub Actions workflow

The repository also keeps `.github/workflows/pages.yml`. It runs on pushes to `main` and supports manual dispatch; it can publish to the `github-pages` environment. Do not dispatch it just to test a pull request. The `Site checks` workflow validates local links and JavaScript without deploying.

## Screenshots

The documentation uses safe placeholders until real screenshots are available. See `assets/screenshots/README.md` for the exact captures needed and redact every API key, recovery code, webhook secret, account identifier and personal detail before committing an image.
