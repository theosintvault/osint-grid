# The OSINT Grid

> Note: This repository tracks the catalog, schema, Python CLI, documentation, and issue reports for The OSINT Grid. The web directory runs at https://theosintvault.io/osint-grid and its frontend source is not hosted here.

A searchable catalog of 3,694 public-record source entries. Use the Python CLI to search the catalog by state or federal source name and URL.

## Input and output

- **Input:** A state name and optional search term, or a search term for federal sources.
- **Output:** Matching source records as JSON in the terminal. The `export` command prints the complete catalog as JSON.

## Privacy and storage

The Python CLI reads `data/sources.json` from the local repository. It does not use browser storage or make network requests. The catalog entries are URLs. The CLI does not open those URLs.

## Use

```sh
python osint-grid.py stats
python osint-grid.py list-states
python osint-grid.py search-state "New Jersey"
python osint-grid.py search-state "California" "court"
python osint-grid.py search-federal "patent"
python osint-grid.py export
```

## What is in this repo

- `.editorconfig`
- `.env.example`
- `.gitattributes`
- `.github/.github/workflows/labeler.yml`
- `.github/.github/workflows/lint.yml`
- `.github/.github/workflows/stale.yml`
- `.github/FUNDING.yml`
- `.github/ISSUE_TEMPLATE/bug_report.md`
- `.github/ISSUE_TEMPLATE/bug_report.yml`
- `.github/ISSUE_TEMPLATE/config.yml`
- `.github/ISSUE_TEMPLATE/data_update.yml`
- `.github/ISSUE_TEMPLATE/feature_request.md`
- `.github/ISSUE_TEMPLATE/feature_request.yml`
- `.github/PULL_REQUEST_TEMPLATE.md`
- `.github/pull_request_template.md`
- `.github/dependabot.yml`
- `.github/workflows/dataset-diff.yml`
- `.github/workflows/docs.yml`
- `.github/workflows/format.yml`
- `.github/workflows/link-check.yml`
- `.github/workflows/publish.yml`
- `.github/workflows/release-notes.yml`
- `.github/workflows/schema-validate.yml`
- `.github/workflows/tests.yml`
- `.gitignore`
- `CHANGELOG.md`
- `CODE_OF_CONDUCT.md`
- `CONTRIBUTING.md`
- `LICENSE`
- `README.md`
- `RELEASE_NOTES.md`
- `SECURITY.md`
- `SUPPORT.md`
- `TOOLKIT.md`
- `data/README.md`
- `data/metadata/tool.json`
- `data/sources.json`
- `data/sources.schema.json`
- `docs/README.md`
- `docs/index.md`
- `docs/launch-post.md`
- `docs/overview.md`
- `docs/project-metadata.md`
- `llms-full.txt`
- `llms.txt`
- `mkdocs.yml`
- `osint-grid.py`
- `tests/test_catalog.py`

## Validate the catalog

```sh
python -m pip install jsonschema
python -c "import json,jsonschema; s=json.load(open('data/sources.schema.json')); d=json.load(open('data/sources.json')); jsonschema.validate(d,s)"
```

Live directory: https://theosintvault.io/osint-grid
