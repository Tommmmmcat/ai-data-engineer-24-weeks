from src.week1.case_management.case import find_case_tool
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