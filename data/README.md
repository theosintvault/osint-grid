# Data catalog

`sources.json` contains the OSINT Grid catalog.

The top-level object has exactly two properties: `federal`, an array of source objects, and `states`, an object keyed by state name. Each state value contains `abbrev` and `sources`. Each source object contains exactly `name` and `url`.

The catalog contains 3,694 entries, calculated from the arrays: 63 federal sources and 3,631 state and district sources.

Validate changes against `sources.schema.json` before committing.
