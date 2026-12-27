"""What the tool costs an agent: tokens, time and memory.  Not for Windows, which can't tell the memory this way.

    python bench/cost.py [--runs 5]

Tokens are given as characters, because each model counts its own way: English text has about four to a token.  Time and
memory are those of the whole program, with the start of Python.  The library is also tried at 10 and 50 times its size.
"""

import argparse
import json
import os
import statistics
import subprocess
import sys
import tempfile
import time
from collections.abc import Sequence
from datetime import datetime
from pathlib import Path

from agent_knowledge.answer import ask
from agent_knowledge.cli import here
from agent_knowledge.library import load
from agent_knowledge.mcp import ALONE, META, TOOL, USE

TOOLS = [sys.executable, "-m", "agent_knowledge"]
QUESTION = "Does Claude Code read AGENTS.md?"


def ran(command: Sequence[str], said: str = "") -> tuple[float, float, float]:
    """Seconds by the clock, seconds of the processor, and the most memory in MB, of one run."""
    begun = time.perf_counter()
    program = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    assert program.stdin and program.stdout
    program.stdin.write(said)
    program.stdin.close()
    program.stdout.read()
    _, code, used = os.wait4(program.pid, 0)
    program.returncode = code
    unit = 1 if sys.platform == "darwin" else 1024  # bytes there, and kilobytes elsewhere
    return time.perf_counter() - begun, used.ru_utime + used.ru_stime, used.ru_maxrss * unit / 1e6


def median(command: Sequence[str], runs: int, said: str = "") -> str:
    clock, processor, memory = (
        statistics.median(each) for each in zip(*(ran(command, said) for _ in range(runs)), strict=True)
    )
    return f"{clock * 1000:.0f} ms | {processor * 1000:.0f} ms | {memory:.0f} MB"


def calls(count: int) -> str:
    """What a client sends for so many questions over MCP."""
    meta = {f"{META}protocolVersion": ALONE, f"{META}clientCapabilities": {}}
    params = {"_meta": meta, "name": "find", "arguments": {"question": QUESTION}}
    return "".join(
        json.dumps({"jsonrpc": "2.0", "id": n, "method": "tools/call", "params": params}) + "\n" for n in range(count)
    )


def larger(root: Path, times: int, folder: Path) -> Path:
    """The library with each entry so many times, under other names."""
    for path in root.rglob("*.md"):
        for number in range(1 if path.name == "index.md" else times):
            name = path.name if path.name == "index.md" else f"{path.stem}-{number}.md"
            place = folder / path.relative_to(root).with_name(name)
            place.parent.mkdir(parents=True, exist_ok=True)
            place.write_bytes(path.read_bytes())
    return folder


def answers(files: Sequence[Path], now: datetime) -> list[int]:
    library = load(here())
    questions = [row["question"] for file in files for row in json.loads(file.read_text("utf-8"))]
    return sorted(len(ask(library, question, now).text()) for question in questions)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--runs", type=int, default=5, help="how often each is measured; the middle one counts")
    given = parser.parse_args()
    sizes = answers(
        [Path(__file__).parent / name for name in ("first.json", "second.json")], datetime.now().astimezone()
    )
    print(f"Characters over MCP before the first question: {len(json.dumps(TOOL)) + len(USE)}")
    tenth = sizes[len(sizes) * 9 // 10]
    print(f"Characters of an answer, {len(sizes)} questions: median {statistics.median(sizes):.0f}, ", end="")
    print(f"nine of ten at most {tenth}, longest {sizes[-1]}\n")
    print("| What | By the clock | Processor | Memory |\n| --- | --- | --- | --- |")
    print(f"| Python by itself | {median([sys.executable, '-c', 'pass'], given.runs)} |")
    for count in (1, 21):
        print(f"| `mcp`, {count} questions | {median([*TOOLS, 'mcp'], given.runs, calls(count))} |")
    with tempfile.TemporaryDirectory() as folder:
        for times in (1, 10, 50):
            root = larger(here(), times, Path(folder, str(times)))
            command = [*TOOLS, "find", "--library", str(root), QUESTION]
            print(f"| `find`, {len(load(root).entries)} entries | {median(command, given.runs)} |")


if __name__ == "__main__":
    main()
