from case_management.storage import save_cases, load_cases


# =====================================
# 1. save_cases() 文件保存测试
# =====================================

def test_save_cases(tmp_path):
    cases = [
        {
            "case_id": 1001,
            "case_name": "案件A",
            "status": "已结案"
        }
    ]

    # 1. 创建临时文件路径
    file_path = tmp_path / "casetest1.json"

    # 2. 调用 save_cases()
    save_cases(cases, file_path)

    # 3. 检查文件是否存在
    assert file_path.exists()


# =====================================
# 2. load_cases() 文件读取测试
# =====================================

def test_load_cases(tmp_path):
    # 准备案件数据
    cases = [
        {
            "case_id": 1001,
            "case_name": "案件A",
            "status": "已结案"
        },
        {
            "case_id": 1002,
            "case_name": "案件B",
            "status": "进行中"
        }
    ]

    # 创建临时文件路径
    file_path = tmp_path / "casetest2.json"

    # 使用 save_cases 保存
    save_cases(cases, file_path)

    # 使用 load_cases 读取
    new_cases = load_cases(file_path)

    # 使用 assert 比较两个列表
    assert new_cases == cases
