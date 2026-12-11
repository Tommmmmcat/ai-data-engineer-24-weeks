# class Case:
#     def __init__(self, case_id: int,case_name: str, status: str) -> None:
#         self.case_id = case_id
#         self.case_name = case_name
#         self.status = status


def create_case(cases: list[dict], case_id: int,case_name: str, status: str) -> dict:
    if case_id <= 0 :
        raise ValueError("当前的案件码必须大于0")
    else:
        for i in cases:
            if i["case_id"] == case_id:
                raise ValueError("当前案件码存在重复，不与添加")
    cases.append({'case_id':case_id, 'case_name':case_name, 'status':status})
    return {'case_id':case_id, 'case_name':case_name, 'status':status}

def find_case(cases: list[dict], case_id: int) -> dict | None:
    for i in cases:
        if i["case_id"] == case_id:
            return i
    return None

def update_case_status(cases: list[dict], case_id: int,
                       new_status: str) -> bool:
    for i in cases:
        if i["case_id"] == case_id:
            i["status"] = new_status
            return True

    return False

def count_closed_cases(cases: list[dict]) -> int:
    count = 0
    for i in cases:
        if  i["status"] == "已结案":
            count += 1
    return count