"""The package keeps the promises of its documents: its layers, no other package, and links that lead somewhere."""

import ast
import re
import sys
import tomllib
from pathlib import Path

import pytest

from agent_knowledge import okf
from agent_knowledge.answer import ask
from agent_knowledge.cli import here
from agent_knowledge.entry import KINDS, OWN, PACES
from agent_knowledge.library import load, problems, write_lists
from bench.search import day

TOP = Path(__file__).parent.parent
SOURCE = TOP / "src" / "agent_knowledge"
DESIGN = (TOP / "docs" / "ARCHITECTURE.md").read_text("utf-8")
LAYERS = re.findall(r"^\| \d+ \| `agent_knowledge\.(\w+)` \|", DESIGN, re.MULTILINE)
DOCUMENTS = [TOP / "README.md", TOP / "AGENTS.md", *sorted((TOP / "docs").glob("*.md")), TOP / "library" / "index.md"]


def wrong_imports(part: str, code: str) -> list[str]:
    """What a part imports and may not: another package, or a part that isn't above it."""
    found = []
    for node in ast.walk(ast.parse(code)):
        if isinstance(node, ast.Import):
            names = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            names = [f"{node.module}.{alias.name}" for alias in node.names]
        else:
            continue
        for name in names:
            top, _, rest = name.partition(".")
            other = rest.partition(".")[0]
            if top == "agent_knowledge":
                if other in LAYERS and part in LAYERS and LAYERS.index(other) >= LAYERS.index(part):
                    found.append(name)
            elif top not in sys.stdlib_module_names:
                found.append(name)
    return found


def test_the_table_names_every_part_and_no_other() -> None:
    assert {path.stem for path in SOURCE.glob("*.py")} - {"__init__", "__main__"} == set(LAYERS)


@pytest.mark.parametrize("path", sorted(SOURCE.glob("*.py")), ids=lambda path: path.stem)
def test_a_part_imports_only_those_above_it(path: Path) -> None:
    assert wrong_imports(path.stem, path.read_text("utf-8")) == []


@pytest.mark.parametrize(
    ("part", "code"),
    [
        ("okf", "import yaml"),
        ("entry", "from agent_knowledge import library"),
        ("search", "from agent_knowledge.answer import size"),
        ("cli", "def later():\n    from openai import OpenAI"),
    ],
)
def test_a_wrong_import_is_found(part: str, code: str) -> None:
    assert len(wrong_imports(part, code)) == 1


def test_it_installs_nothing_else() -> None:
    project = tomllib.loads((TOP / "pyproject.toml").read_text("utf-8"))["project"]
    assert project["dependencies"] == [] and "dependencies" not in project["dynamic"]


@pytest.mark.parametrize("path", DOCUMENTS, ids=lambda path: path.name)
def test_every_link_in_a_document_leads_to_a_file(path: Path) -> None:
    links = re.findall(r"\]\((?!https?://)([^)#\s]+)(?:#[^)]*)?\)", path.read_text("utf-8"))
    assert [link for link in links if not (path.parent / link).exists()] == []


def test_the_guide_for_entries_knows_every_field_kind_and_pace() -> None:
    guide = (TOP / "docs" / "ENTRIES.md").read_text("utf-8")
    fields = {"kind", "pace", "limits", "rests-on", "against", "wrong-if", "asked", "where", "read"}
    assert [name for name in fields if f"`{OWN}{name}`" not in guide] == []
    assert [name for name in KINDS if f"`{name}`" not in guide] == []
    assert [name for name, days in PACES.items() if not re.search(rf"`{name}`: [^.]*{days} days", guide)] == []


def test_the_examples_in_the_guide_make_a_library(tmp_path: Path) -> None:
    entry, index = re.findall(r"```markdown\n(.*?)```", (TOP / "docs" / "ENTRIES.md").read_text("utf-8"), re.DOTALL)
    (tmp_path / "claims").mkdir()
    (tmp_path / "claims" / "herons.md").write_text(entry, "utf-8")
    (tmp_path / "index.md").write_text(index, "utf-8")
    write_lists(tmp_path, load(tmp_path))
    assert problems(tmp_path) == [] and load(tmp_path).entries["/claims/herons"].status == "draft"


def test_the_answer_in_the_readme_is_what_the_library_says() -> None:
    asked, _, answer = (TOP / "README.md").read_text("utf-8").partition("```text\n")
    question = asked.partition('agent-knowledge find "')[2].partition('"')[0]
    library = load(TOP / "library")
    shown_first = ask(library, question, day(library)).text().partition("\n\n[/")[0]
    assert answer.partition("\n```")[0] == shown_first


def test_the_package_brings_the_library_along() -> None:
    fields, _ = okf.read((here() / "index.md").read_text("utf-8"))
    assert fields["title"] == "Agent Knowledge"
