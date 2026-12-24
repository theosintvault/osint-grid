# Contributing

Changes to the catalog should point to real public-record sources. Check the source page before adding or changing an entry.

## Catalog changes

When editing `data/sources.json`:

- Use the official agency or government URL when available.
- Keep existing IDs stable and unique.
- Use the correct state or federal grouping.
- Keep names and jurisdiction labels clear.
- Do not add guessed URLs or copied links that have not been checked.
- If a source has moved, update its URL. If it is no longer available, mark it deprecated rather than silently deleting the record.

Validate the JSON against `data/sources.schema.json` and run the tests before opening a pull request.

## Code and documentation

Keep changes limited to the issue being fixed. Include the command or steps used to test code changes. Do not claim that a source is live or accessible unless you checked it.

## Pull requests

Explain what changed and why. Include the affected source names and URLs for catalog edits. Link the related issue when there is one.

For security issues, follow [SECURITY.md](SECURITY.md) instead of posting details in a public issue.
