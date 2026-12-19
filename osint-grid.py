import argparse
import json
from pathlib import Path
from typing import Any

DATA_PATH = Path(__file__).resolve().parent / "data" / "sources.json"


def load_catalog(path: Path = DATA_PATH) -> dict[str, Any]:
    with path.open(encoding="utf-8") as source_file:
        catalog = json.load(source_file)
    if set(catalog) != {"federal", "states"}:
        raise ValueError("Catalog must contain federal and states")
    return catalog


def source_count(catalog: dict[str, Any]) -> int:
    return len(catalog["federal"]) + sum(
        len(state["sources"]) for state in catalog["states"].values()
    )


def search_sources(sources: list[dict[str, str]], query: str) -> list[dict[str, str]]:
    term = query.casefold()
    return [
        source for source in sources
        if term in source["name"].casefold() or term in source["url"].casefold()
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description="Search the OSINT Grid source catalog.")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list-states")
    state = commands.add_parser("search-state")
    state.add_argument("state")
    state.add_argument("query", nargs="?", default="")
    federal = commands.add_parser("search-federal")
    federal.add_argument("query", nargs="?", default="")
    commands.add_parser("stats")
    commands.add_parser("export")
    args = parser.parse_args()
    catalog = load_catalog()

    if args.command == "list-states":
        for name, details in catalog["states"].items():
            print(f"{name} ({details['abbrev']})")
    elif args.command == "search-state":
        name = next((key for key in catalog["states"] if key.casefold() == args.state.casefold()), None)
        if name is None:
            parser.error(f"Unknown state: {args.state}")
        details = catalog["states"][name]
        print(json.dumps({"state": name, "abbrev": details["abbrev"], "sources": search_sources(details["sources"], args.query)}, indent=2))
    elif args.command == "search-federal":
        print(json.dumps(search_sources(catalog["federal"], args.query), indent=2))
    elif args.command == "stats":
        state_total = sum(len(item["sources"]) for item in catalog["states"].values())
        print(json.dumps({"states": len(catalog["states"]), "federal_sources": len(catalog["federal"]), "state_sources": state_total, "total_sources": source_count(catalog)}, indent=2))
    elif args.command == "export":
        print(json.dumps(catalog, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
