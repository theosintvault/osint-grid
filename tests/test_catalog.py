import json
from pathlib import Path


def load_catalog():
    return json.loads(Path("data/sources.json").read_text(encoding="utf-8"))


def test_catalog_matches_source_structure():
    catalog = load_catalog()
    assert set(catalog) == {"federal", "states"}
    assert isinstance(catalog["federal"], list)
    assert all(set(item) == {"name", "url"} for item in catalog["federal"])
    assert len(catalog["states"]) == 51
    for state in catalog["states"].values():
        assert {"abbrev", "sources"} <= set(state)
        assert isinstance(state["abbrev"], str)
        assert len(state["abbrev"]) == 2
        assert isinstance(state["sources"], list)
        assert all(set(item) == {"name", "url"} for item in state["sources"])


def test_catalog_entry_count():
    catalog = load_catalog()
    total = len(catalog["federal"]) + sum(
        len(state["sources"]) for state in catalog["states"].values()
    )
    assert total == 3694


def test_state_metadata_is_optional():
    catalog = load_catalog()
    assert all(
        {"abbrev", "sources"} <= set(state)
        for state in catalog["states"].values()
    )
