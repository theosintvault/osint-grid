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

- `.editorconfig`, `.env.example`, `.gitattributes`, `.gitignore`: repository settings.
- `.github/`: issue forms, pull request templates, and Actions workflows.
- `CHANGELOG.md`, `RELEASE_NOTES.md`: release history.
- `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `SECURITY.md`, `SUPPORT.md`: project policies.
- `LICENSE`: license.
- `TOOLKIT.md`: relationship to related OSINT Vault repositories.
- `data/README.md`: catalog format notes.
- `data/metadata/tool.json`: tool metadata.
- `data/sources.json`: the 3,694-entry catalog.
- `data/sources.schema.json`: JSON schema.
- `docs/`: project documentation and launch copy.
- `llms.txt`, `llms-full.txt`: machine-readable project descriptions.
- `mkdocs.yml`: documentation site configuration.
- `osint-grid.py`: local catalog search and export CLI.
- `tests/test_catalog.py`: catalog tests.

## Validate the catalog

```sh
python -m pip install jsonschema
python -c "import json,jsonschema; s=json.load(open('data/sources.schema.json')); d=json.load(open('data/sources.json')); jsonschema.validate(d,s)"
```

Live directory: https://theosintvault.io/osint-grid
