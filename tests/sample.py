"""Entries for the tests.  All of them are invented."""

from datetime import datetime
from pathlib import Path
from typing import Any

from agent_knowledge import okf
from agent_knowledge.entry import OWN

HOME = "https://github.com/acme/facts/blob/main/library"
DAY = okf.moment("2030-02-01")


def fields(**changes: Any) -> dict[str, Any]:
    """The fields of a sound claim.  own_kind stands for x-agent-knowledge-kind, and None leaves one out."""
    found: dict[str, Any] = {
        "type": "Claim",
        "title": "Herons sleep on one leg",
        "tags": ["herons"],
        "status": "stable",
        "generated": {"by": "process:first-reader", "at": "2030-01-01T10:00:00Z"},
        "verified": [{"by": "process:second-reader", "at": "2030-01-02T10:00:00Z"}],
        "stale_after": "2030-04-01",
        "sources": [
            {
                "id": "atlas",
                "resource": "https://acme.org/atlas",
                f"{OWN}where": "Page 4",
                f"{OWN}read": "2030-01-01",
            }
        ],
        f"{OWN}kind": "read",
        f"{OWN}pace": "fast",
        f"{OWN}limits": "Grey herons only.",
    }
    for name, value in changes.items():
        found[OWN + name.removeprefix("own_").replace("_", "-") if name.startswith("own_") else name] = value
    return {name: value for name, value in found.items() if value is not None}


def text(body: str = "They do so in all weathers.[^atlas]", **changes: Any) -> str:
    return okf.write(fields(**changes), body + "\n")


def library(root: Path, entries: dict[str, str], home: str = HOME) -> Path:
    """A library in a folder, from the text of each entry by its id."""
    root.mkdir(parents=True, exist_ok=True)
    for id, content in entries.items():
        path = root / f"{id[1:]}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, "utf-8", newline="\n")
    index = okf.write({"okf_version": okf.VERSION, f"{OWN}home": home}, "# Invented facts\n")
    (root / "index.md").write_text(index, "utf-8", newline="\n")
    return root


def day(text: str) -> datetime:
    return okf.moment(text)
