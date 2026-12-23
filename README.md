# Tony's Jagged Alliance Series Systems & Tactics Guide

A mechanics-first technical reference for:

- Jagged Alliance 2 v1.12
- Jagged Alliance 2: Wildfire

This project documents:

- Cross-version differences
- Combat systems
- Stealth & vision
- AI behavior
- Tactical doctrine

Unlike most guides, this archive focuses on **how the engine actually works**, not walkthroughs.

Live site: <https://tony9527167.github.io/jas-guide/>

## Use MkDocs build a static site

Build requirement:

- Python 3.12 (used by CI)

Preview: `mkdocs serve`

Build:

- `python -m venv $HOME/py`
- `pip install -r requirements.txt`
- `mkdocs build`

## Deploy to GitHub Pages

In the repository's **Settings → Pages → Build and deployment**, set **Source**
to **GitHub Actions**.

The workflow in `.github/workflows/pages.yml` builds pull requests and deploys
pushes to `master`. You can also run it manually from the **Actions** tab on
`master`. It installs `requirements.txt`, builds the site with MkDocs, and
publishes the `site` directory using the built-in `GITHUB_TOKEN`; no custom
deployment secret is needed.
