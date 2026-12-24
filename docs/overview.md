# OSINT Grid

The catalog contains 3,694 entries: 63 federal sources and 3,631 state and district sources.

## Catalog file

`data/sources.json` has two top-level keys:

- `federal`: an array of federal source records.
- `states`: an object keyed by state name. Each state has an abbreviation and a list of source records.

Each source record contains a name and URL.

## Python utility

`osint-grid.py` reads the local JSON file. It can list states, show catalog counts, search state or federal entries, and export the catalog as JSON.

The CLI does not open or test the URLs. Check the source website before using a link in an investigation.

## Updating the catalog

Keep source names and URLs tied to the correct agency or office. Prefer official government pages. Validate changes against `data/sources.schema.json` and run the tests before committing.
