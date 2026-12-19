import json
from pathlib import Path


def test_catalog_matches_source_structure():
    catalog = json.loads(Path("data/sources.json").read_text(encoding="utf-8"))
    assert set(catalog) == {"federal", "states"}
    assert all(set(item) == {"name", "url"} for item in catalog["federal"])
    assert len(catalog["states"]) == 51
    for state in catalog["states"].values():
        assert {"abbrev", "sources"} <= set(state)
        assert set(state) <= {"abbrev", "sources", "source_count", "categories", "cat_count"}
        assert all(set(item) == {"name", "url"} for item in state["sources"])


def test_catalog_entry_count():
    catalog = json.loads(Path("data/sources.json").read_text(encoding="utf-8"))
    total = len(catalog["federal"]) + sum(
        len(state["sources"]) for state in catalog["states"].values()
    )
    assert total == 3694


def test_catalog_state_metadata_is_retained():
    catalog = json.loads(Path("data/sources.json").read_text(encoding="utf-8"))
    assert all("source_count" in state for state in catalog["states"].values())
    assert all("categories" in state for state in catalog["states"].values())
