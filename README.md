# The OSINT Grid

The OSINT Grid is a directory of public-records sources for research, investigations, due diligence, compliance, and journalism.

The catalog contains 3,694 entries: 63 federal sources and 3,631 sources across 51 state and district records. The total is calculated from the arrays in `data/sources.json`.

## Catalog structure

The top-level JSON object contains exactly two properties:

- `federal`: an array of source objects.
- `states`: an object keyed by state name. Each value contains `abbrev` and `sources`.

Each source object contains exactly `name` and `url`. The structure is defined in `data/sources.schema.json`.

## Repository contents

- `data/sources.json`: source catalog
- `data/sources.schema.json`: catalog schema
- `osint-grid.py`: command-line search and export utility
- `docs/`: project documentation

## Use

```sh
python osint-grid.py stats
python osint-grid.py list-states
python osint-grid.py search-state "New Jersey"
python osint-grid.py search-state "California" "court"
python osint-grid.py search-federal "patent"
python osint-grid.py export
```

## Validation

Install `jsonschema` and validate the catalog:

```sh
python -m pip install jsonschema
python -c "import json,jsonschema; s=json.load(open('data/sources.schema.json')); d=json.load(open('data/sources.json')); jsonschema.validate(d,s)"
```

The catalog is an index. Confirm current availability and access terms with each source before relying on it.
