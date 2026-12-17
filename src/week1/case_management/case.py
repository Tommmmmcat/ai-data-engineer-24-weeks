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

def find_case(cases: list[dict], case_id: int,include_history:bool=False) -> dict | None:
    for i in cases:
        new_case = i.copy()
        if i["case_id"] == case_id:
            if not include_history:
                new_case.pop("history",None)
            return new_case
    return None

def find_case_tool(cases: list[dict], case_id: int,include_history:bool=False) -> dict | None:
    #第一步：检查 case_id 是否为整数
    # 提示：isinstance()
    if isinstance(case_id,bool) or not isinstance(case_id,int):
        raise TypeError("case_id 必须是整数")
    # 第二步：检查 case_id 是否大于 0
    # 不符合条件时抛出 ValueError
    elif (case_id <= 0) :
        raise ValueError("case_id 大于 0")
    # 第三步：调用原来的 find_case()
    # 提示：return
    else:
        return find_case(cases, case_id,include_history)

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