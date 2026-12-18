# 要求：
# 1. 给参数 a 和 b 增加整数类型注解。
# 2. 给函数增加返回值类型注解。
# 3. 不改变原来的计算逻辑。
# 4. 调用函数，验证结果


def multiply(a:int or float, b:int or float) -> int or float:
    return a * b

print(multiply(3,3))
print(multiply(3,4.4))

# 要求：
# 1. 给 cases 增加类型注解。
# 2. 给返回值增加类型注解。
# 3. 准备三个案件，其中两个已结案。
# 4. 调用函数并输出结果。

cases = [
    {
        "case_id": 1001,
        "status": "已结案"
    },
    {
        "case_id": 1002,
        "status": "执行中"
    },
    {
        "case_id": 1003,
        "status": "已结案"
    }
]

def count_closed_cases(cases:list[dict]) ->int:
    count = 0

    for case in cases:
        if case.get("status") == "已结案":
            count += 1

    return count

print(count_closed_cases(cases))

# 要求：
# 1. 给参数添加类型注解。
# 2. 给返回值添加类型注解。
# 3. 判断案件编号是否大于零。
# 4. 如果小于等于零，使用 raise 抛出 ValueError。
# 5. 合法时返回 "案件创建成功"
def create_case(case_id:int) -> str:
    #请编写代码
    if case_id <= 0 :
        raise ValueError("案件编号小于0")
    return "案件创建成功"

print(create_case(10001))
# print(create_case(-100))
print(isinstance(10001, int))
print(isinstance(10001, float))