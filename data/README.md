# Catalog data

The catalog is stored in `sources.json`.

The JSON object has two top-level keys:

- `federal`: an array of source records.
- `states`: an object keyed by state name. Each state contains an abbreviation and a `sources` array.

Each source record has a `name` and a `url`.

The current file contains 3,694 entries: 63 federal and 3,631 state and district entries.

Check the source URL before adding or changing a record. Validate the file against `sources.schema.json` before committing.
