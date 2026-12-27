"""The tool as an agent's program meets it, in the newest revision of the protocol and in older ones."""

import io
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

import pytest
from sample import DAY, library, text

from agent_knowledge.mcp import ALONE, META, OLDER, TOOL, Server

MODERN = {f"{META}protocolVersion": ALONE, f"{META}clientCapabilities": {}}


@pytest.fixture
def root(tmp_path: Path) -> Path:
    return library(tmp_path, {"/claims/herons": text()})


def say(root: Path, *messages: Any) -> list[Any]:
    out = io.StringIO()
    lines = [message if isinstance(message, str) else json.dumps(message) for message in messages]
    Server(root, lambda: DAY).serve(lines, out)
    return [json.loads(line) for line in out.getvalue().splitlines()]


def ask(method: str, id: int = 1, meta: Any = None, **params: Any) -> dict[str, Any]:
    more = {"_meta": meta} if meta else {}
    return {"jsonrpc": "2.0", "id": id, "method": method, "params": params | more}


def find(id: int = 1, meta: Any = None, **arguments: Any) -> dict[str, Any]:
    return ask("tools/call", id, meta, name="find", arguments=arguments)


def test_a_newer_client_needs_no_beginning(root: Path) -> None:
    offer, tools, found = say(
        root, ask("server/discover", 1, MODERN), ask("tools/list", 2, MODERN), find(3, MODERN, question="herons")
    )
    assert offer["result"]["supportedVersions"][0] == ALONE
    assert tools["result"]["tools"] == [TOOL]
    assert found["id"] == 3 and not found["result"]["isError"]
    assert "[/claims/herons]" in found["result"]["content"][0]["text"]
    assert all(each["result"]["resultType"] == "complete" for each in (offer, tools, found))


@pytest.mark.parametrize(
    ("wanted", "agreed"), [*[(each, each) for each in OLDER], ("2026-01-01", OLDER[0]), (None, OLDER[0])]
)
def test_an_older_client_begins_with_initialize(root: Path, wanted: str | None, agreed: str) -> None:
    begun, tools, found = say(
        root,
        ask("initialize", protocolVersion=wanted),
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        ask("tools/list", 2),
        find(3, question="herons"),
    )
    assert begun["result"]["protocolVersion"] == agreed
    assert tools["result"] == {"tools": [TOOL]}
    assert "[/claims/herons]" in found["result"]["content"][0]["text"]


def test_several_messages_at_once_get_several_answers(root: Path) -> None:
    begin = ask("initialize", protocolVersion="2025-03-26")
    _, both = say(root, begin, [ask("ping", 2), {"jsonrpc": "2.0", "method": "notifications/x"}, ask("ping", 3)])
    assert [each["id"] for each in both] == [2, 3]


@pytest.mark.parametrize(
    ("message", "code"),
    [
        ("{", -32700),
        pytest.param("[" * 100_000, -32700, id="nested too deep"),
        ([], -32600),
        ({"id": 1}, -32600),
        ({"id": None, "method": "ping"}, -32600),
        (ask("tools/list"), -32602),
        (ask("tools/list", meta={f"{META}protocolVersion": "2030-01-01"}), -32022),
        (ask("tools/list", meta={f"{META}protocolVersion": ALONE}), -32602),
        (ask("tools/list", meta={f"{META}protocolVersion": None}), -32602),
        (
            json.dumps(ask("tools/list", meta={f"{META}protocolVersion": 0})).replace(": 0", ": 1e999"),
            -32602,
        ),
        (ask("resources/list", meta=MODERN), -32601),
        (ask("ping", meta=MODERN), -32601),
        (ask("tools/call", meta=MODERN, name="write"), -32602),
    ],
)
def test_what_is_wrong_gets_an_error_and_ends_nothing(root: Path, message: Any, code: int) -> None:
    refused, found = say(root, message, find(9, MODERN, question="herons"))
    assert refused["error"]["code"] == code and refused["error"].get("data") != {}
    if isinstance(message, dict):
        assert refused.get("id") == message.get("id")
    assert found["id"] == 9


@pytest.mark.parametrize(
    "more", [{"question": None}, {"question": " "}, {"budget": 0}, {"budget": True}, {"budget": 1.5}, {"x": 1}]
)
def test_wrong_arguments_are_told_to_the_model(root: Path, more: dict[str, Any]) -> None:
    (answer,) = say(root, ask("tools/call", meta=MODERN, name="find", arguments={"question": "herons"} | more))
    assert answer["result"]["isError"]


def test_the_least_and_the_largest_budget_are_taken(root: Path) -> None:
    for budget in (1, 500.0, TOOL["inputSchema"]["properties"]["budget"]["maximum"]):
        (answer,) = say(root, find(meta=MODERN, question="herons", budget=budget))
        assert not answer["result"]["isError"]


def test_the_tool_says_that_it_only_reads() -> None:
    assert TOOL["annotations"] == {"readOnlyHint": True, "openWorldHint": False}
    assert TOOL["inputSchema"]["additionalProperties"] is False


def test_a_library_that_is_gone_is_no_empty_answer(root: Path) -> None:
    (root / "index.md").unlink()
    (answer,) = say(root, find(meta=MODERN, question="herons"))
    assert answer["result"]["isError"]
    assert answer["result"]["content"][0]["text"].startswith("Could not look:")


def test_a_gap_is_a_failure_only_if_there_is_no_answer(root: Path) -> None:
    (root / "claims/broken.md").write_text("no fields")
    found, none = say(root, find(meta=MODERN, question="herons"), find(meta=MODERN, question="football"))
    assert not found["result"]["isError"] and none["result"]["isError"]
    for answer in (found, none):
        assert "Could not look everywhere" in answer["result"]["content"][0]["text"]


def test_an_older_client_may_ask_whether_the_server_is_there_before_it_begins(root: Path) -> None:
    assert say(root, ask("ping"))[0]["result"] == {}


def test_a_log_that_can_not_be_written_costs_no_answer(root: Path, capsys: pytest.CaptureFixture[str]) -> None:
    out = io.StringIO()
    asked = find(meta=MODERN, question="herons \ud83d")
    Server(root, lambda: DAY, root / "gone" / "log.jsonl").serve([json.dumps(asked)], out)
    assert "[/claims/herons]" in json.loads(out.getvalue())["result"]["content"][0]["text"]
    assert "nothing was written to the log" in capsys.readouterr().err
    Server(root, lambda: DAY, root / "log.jsonl").serve([json.dumps(asked)], out)
    assert json.loads((root / "log.jsonl").read_text("utf-8"))["question"] == "herons \ud83d"


def test_the_command_serves_a_client(root: Path) -> None:
    lines = json.dumps(find(meta=MODERN, question="herons")) + "\n"
    log = root / "log.jsonl"
    command = [sys.executable, "-m", "agent_knowledge", "mcp", "--library", str(root), "--log", str(log)]
    done = subprocess.run(command, input=lines, capture_output=True, text=True, encoding="utf-8", timeout=60)
    assert done.returncode == 0, done.stderr
    assert "[/claims/herons]" in json.loads(done.stdout)["result"]["content"][0]["text"]
    assert json.loads(log.read_text("utf-8"))["entries"] == ["/claims/herons"]
