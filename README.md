# The OSINT Grid

The OSINT Grid is a catalog of public-record websites. It currently contains 3,694 entries: 63 federal sources and 3,631 state and district sources.

The catalog is in `data/sources.json`. Each record has a source name and URL. The state records are grouped by state. Federal sources are kept in a separate list.

This repository contains the catalog, its JSON schema, a Python search and export script, tests, and documentation. The live directory is at https://theosintvault.io/osint-grid. The website's frontend source is maintained elsewhere.

## Search the catalog

Python 3.10 or later.

```sh
python osint-grid.py stats
python osint-grid.py list-states
python osint-grid.py search-state "New Jersey"
python osint-grid.py search-state "California" "court"
python osint-grid.py search-federal "patent"
python osint-grid.py export
```

The CLI reads the local JSON file. It does not visit the URLs or check whether a source is online.

## Validate changes

Install the schema validator and check the catalog:

```sh
python -m pip install jsonschema
python -c "import json,jsonschema; s=json.load(open('data/sources.schema.json')); d=json.load(open('data/sources.json')); jsonschema.validate(d,s)"
```

Run the test suite with:

```sh
python -m pytest
```

## Updating sources

Use the official government or agency URL when one is available. Check the page before adding it. If a source moves, update the URL and keep the record tied to the same agency or office. Do not treat a URL as verified just because it appears in another directory.

See [CONTRIBUTING.md](CONTRIBUTING.md) before sending a change.
