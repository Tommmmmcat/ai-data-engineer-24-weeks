"""Day 10 的测试依赖实战项目，实战项目无需导入学习代码。"""

import json
from unittest.mock import MagicMock

from learning.week02 import day10_agent


def test_tool_results(monkeypatch, capsys):
    client = MagicMock()
    monkeypatch.setattr(day10_agent, "create_client", lambda: client)
    client.__enter__.return_value = client
    create = client.chat.completions.create

    first = MagicMock()
    message = first.choices[0].message
    message.model_dump.return_value = {"role": "assistant"}
    query = MagicMock(id="query")
    query.function.name = "find_case"
    query.function.arguments = '{"case_id": 1001}'
    invalid = MagicMock(id="invalid")
    invalid.function.arguments = "{"
    message.tool_calls = [query, invalid]
    final = MagicMock()
    final.choices[0].message.content = "已结案"
    create.side_effect = [first, final]

    day10_agent.main()

    assert capsys.readouterr().out.strip() == "已结案"
    assert create.call_count == 2
    messages = create.call_args.kwargs["messages"]
    assert [m["role"] for m in messages] == ["user", "assistant", "tool", "tool"]
    assert [m["tool_call_id"] for m in messages[2:]] == ["query", "invalid"]
    assert json.loads(messages[2]["content"])["data"]["case_id"] == 1001
    assert json.loads(messages[3]["content"])["error"] == "invalid_json"
