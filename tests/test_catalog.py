import json
from pathlib import Path


def test_catalog_matches_flat_structure():
    catalog = json.loads(Path("data/sources.json").read_text(encoding="utf-8"))
    assert set(catalog) == {"federal", "states"}
    assert all(set(item) == {"name", "url"} for item in catalog["federal"])
    for state in catalog["states"].values():
        assert set(state) == {"abbrev", "sources"}
        assert all(set(item) == {"name", "url"} for item in state["sources"])


def test_catalog_entry_count():
    catalog = json.loads(Path("data/sources.json").read_text(encoding="utf-8"))
    total = len(catalog["federal"]) + sum(len(state["sources"]) for state in catalog["states"].values())
    assert total == 3694
