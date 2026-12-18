import pytest

from case_management.case import find_case_tool
from case_management.tools import get_tool, llm_tools, tool_schemas, tools


def test_find_case_tool():
    cases = [
        {
            "case_id": 1001,
            "case_name": "案件A",
            "status": "已结案"
        }
    ]

    # 1. 调用 find_case_tool()
    case = find_case_tool(cases,1001)
    # 2. 判断返回值是否为字典
    assert isinstance(case,dict)
    # 3. 判断返回案件编号是否为1001
    assert case["case_id"] == 1001

def test_find_case_without_history():
    cases = [
        {
            "case_id": 1001,
            "case_name": "案件A",
            "status": "已结案",
            "history": ["立案", "审理中", "已结案"]
        }
    ]
    case = find_case_tool(cases, 1001)
    assert "history" not in case



    assert "history" in cases[0]


def test_find_case_with_history():
    cases = [
        {
            "case_id": 1001,
            "case_name": "案件A",
            "status": "已结案",
            "history": ["立案", "审理中", "已结案"]
        }
    ]


    case = find_case_tool(cases, 1001, True)
    assert "history" in case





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



def test_registered_tools_match_descriptions():
    names = {item["function"]["name"] for item in llm_tools}
    assert names == set(tools) == set(tool_schemas)
    assert get_tool("find_case") is find_case_tool
    with pytest.raises(KeyError):
        get_tool("delete_case")
