"""调度层单独验证参数和业务错误，不需要模型。"""

import pytest

from case_management.agent import example_cases
from case_management.dispatcher import dispatch_tool
from case_management.tools import tool_schemas, tools


@pytest.mark.parametrize(
    "name, arguments, error",
    [
        ("delete_case", {}, "tool_not_found"),
        ("find_case", {"case_id": -1}, "schema_validation_error"),
        ("find_case", {"case_id": "abc"}, "schema_validation_error"),
        ("create_case", {"case_id": 1001, "case_name": "案件B", "status": "立案"}, "invalid_argument"),
    ],
)
def test_dispatch_failure(name, arguments, error):
    cases = example_cases()
    result = dispatch_tool({"name": name, "arguments": arguments}, tools, tool_schemas, cases)
    assert result["success"] is False
    assert result["error"] == error
    assert result["data"] is None
    assert cases == example_cases()


def test_dispatch_find_case():
    result = dispatch_tool(
        {"name": "find_case", "arguments": {"case_id": 1001}},
        tools, tool_schemas, example_cases(),
    )
    assert result["success"] is True
    assert isinstance(result["data"], dict)
    assert result["data"]["case_id"] == 1001
