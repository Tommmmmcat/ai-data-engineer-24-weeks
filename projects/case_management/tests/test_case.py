import pytest

from case_management.case import (
    create_case,
    find_case,
    update_case_status,
    count_closed_cases
)


# =====================================
# 1. find_case() 查询案件测试
# =====================================

def test_find_case():
    cases = [
        {
            "case_id": 1001,
            "case_name": "案件A",
            "status": "已结案"
        }
    ]

    # 测试查询存在的案件
    assert isinstance(find_case(cases, 1001), dict) == True

    # 测试查询不存在的案件
    assert (find_case(cases, 1002) is None) == True


# =====================================
# 2. create_case() 正常创建测试
# =====================================

def test_create_case():
    cases = []

    # 1. 创建案件
    assert isinstance(
        create_case(cases, 1001, "诈骗案", "已办结"),
        dict
    ) == True

    # 2. 判断返回结果
    assert cases[0]["case_id"] == 1001

    # 3. 判断案件列表是否增加
    assert len(cases) == 1


# =====================================
# 3. create_case() 重复编号异常测试
# =====================================

def test_create_case_duplicate():
    cases = [
        {
            "case_id": 1001,
            "case_name": "案件A",
            "status": "已结案"
        }
    ]

    with pytest.raises(ValueError):
        create_case(cases, 1001, "案件A", "已结案")


# =====================================
# 4. create_case() 非法编号异常测试
# =====================================

def test_create_case_invalid_id():
    cases = []

    with pytest.raises(ValueError):
        create_case(cases, -1, "案件A", "已结案")


# =====================================
# 5. update_case_status() 修改案件测试
# =====================================

def test_update_case_status():
    cases = [
        {
            "case_id": 1001,
            "case_name": "案件A",
            "status": "已结案"
        }
    ]

    # 1. 测试修改成功
    assert update_case_status(cases, 1001, "进行中") == True

    # 2. 测试修改不存在的案件
    assert update_case_status(cases, 1003, "进行中") == False

    # 3. 判断案件状态是否真的改变
    assert cases[0].get("status") == "进行中"


# =====================================
# 6. count_closed_cases() 统计测试
# =====================================

def test_count_closed_cases():
    cases = [
        {"case_id": 1001, "status": "已结案"},
        {"case_id": 1002, "status": "执行中"},
        {"case_id": 1003, "status": "已结案"}
    ]

    assert count_closed_cases(cases) == 2
