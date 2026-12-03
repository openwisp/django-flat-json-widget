# AGENTS.md

## Project Overview

`django-flat-json-widget` provides a Django form widget for editing JSON.
The widget and its static assets live in `flat_json_widget/`. Tests live in
`flat_json_widget/tests.py` and `tests/`.

## Development and CI

- Use `README.rst` for local development and `.github/workflows/ci.yml` for
  supported Python and Django versions and CI commands.
- Run `./run-qa-checks` for QA and `./runtests` for the full suite. Pass a Django
  test label to `./runtests` for a focused run. Keep accepted test flags on an
  explicit allowlist.
- Keep Selenium tests headless in CI and keep regression tests in the default
  `./runtests` run.
- Add CI dependencies to `./install-ci-deps.sh` and cache them. Keep cache inputs
  in sync with the installer and dependency files. Follow the shared structure
  and internal naming in `.github/workflows/ci.yml` so OpenWISP automation works
  across repositories.
