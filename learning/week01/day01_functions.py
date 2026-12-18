def calculate_case_total(data):
    for i in data:
        total = 0
        for j in i:
            total += j
    return total

def check_data(source_count, target_count):
    if source_count == target_count:
        return "数据一致"
    else:
        return "数据不一致"

#todo 题目：计算列表中所有大于 100 的数字之和
def calculate_total(data):
    # 请编写代码
    total = 0
    for i in data:
        if i>100:
            total += i
    return total