def create_case(case_id: int) -> str:
    if case_id <= 0:
        raise ValueError("案件编号必须大于0")

    return "案件创建成功"

def multiply(a: int, b: int) -> int:
    return a * b


def check_status(status: str) -> bool:
    return status == "已结案"