
import pytest

from case import find_case_tool

def test_find_case_tool():
    cases = [
        {
            "case_id": 1001,
            "case_name": "案件A",
            "status": "已结案"
        }
    ]

    case = find_case_tool(cases, 1001)

    assert isinstance(case, dict)
    assert case["case_id"] == 1001

def test_find_case_tool_invalid_type():
    cases = []
    # 1. 使用 pytest.raises() 捕获异常
    with pytest.raises(TypeError):
        # 2. 调用 find_case_tool()
        find_case_tool(cases,"asd")


def test_find_case_tool_invalid_id():
    cases = []
    # 使用 pytest.raises() 捕获异常
    with pytest.raises(ValueError):
        # 调用 find_case_tool()
        find_case_tool(cases,-1)

def test_find_case_tool_not_found():
    cases = [
        {
            "case_id": 1001,
            "case_name": "案件A",
            "status": "已结案"
        }
    ]
    assert find_case_tool(cases,1222) is None

