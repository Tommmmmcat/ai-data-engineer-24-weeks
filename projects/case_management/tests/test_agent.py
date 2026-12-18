"""用模拟模型响应验证工具调度，不需要 API 密钥。"""

import json
from unittest.mock import MagicMock

from openai.types.chat import ChatCompletion

from case_management import agent


def response(content=None, calls=None):
    return ChatCompletion.model_validate({
        "id": "test",
        "model": "offline",
        "object": "chat.completion",
        "created": 0,
        "choices": [{
            "index": 0,
            "finish_reason": "tool_calls" if calls else "stop",
            "message": {"role": "assistant", "content": content, "tool_calls": calls},
        }],
    })


def test_direct_answer():
    client = MagicMock()
    create = client.chat.completions.create
    create.return_value = response("你好")
    assert agent.run_agent("你好", [], client) == "你好"
    create.assert_called_once()


def test_tool_messages():
    client = MagicMock()
    create = client.chat.completions.create
    new_case = {"case_id": 1002, "case_name": "案件B", "status": "立案"}
    calls = [
        ("create_case", json.dumps(new_case)),
        ("find_case", '{"case_id": 1002}'),
        ("find_case", "{"),
    ]
    create.side_effect = [
        response(calls=[
            {"id": str(i), "type": "function", "function": {"name": name, "arguments": args}}
            for i, (name, args) in enumerate(calls)
        ]),
        response("已立案"),
    ]

    assert agent.run_agent("创建后查询", [], client) == "已立案"

    assert create.call_count == 2
    messages = create.call_args.kwargs["messages"]
    assert [m["role"] for m in messages] == ["user", "assistant", "tool", "tool", "tool"]
    assert [m["tool_call_id"] for m in messages[2:]] == ["0", "1", "2"]
    results = [json.loads(m["content"]) for m in messages[2:]]
    assert results[0]["data"] == results[1]["data"] == new_case
    assert results[2]["error"] == "invalid_json"
