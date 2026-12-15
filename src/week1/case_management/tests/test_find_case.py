from case import find_case_tool
import pytest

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



