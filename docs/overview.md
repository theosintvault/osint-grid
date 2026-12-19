# OSINT Grid Overview

The OSINT Grid catalog contains 3,694 source entries: 63 federal sources and 3,631 state and district sources across 51 records.

## Catalog structure

The data file has two top-level properties. `federal` is an array of source objects. `states` is an object keyed by state name. Each state value contains a two-letter `abbrev` and a `sources` array. Every source object contains a `name` and `url`.

## Command-line utility

`osint-grid.py` reads this structure directly from `data/sources.json`. It supports state searches, federal searches, catalog statistics, state listing, and JSON export.

## Data maintenance

The total is calculated from the current arrays at runtime. Source names and URLs are retained as supplied in the catalog. Check availability and access terms with the source owner before use.
