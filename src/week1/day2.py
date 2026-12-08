# 创建一个名为 case_ids 的列表，包含 1001、1002、1003。然后完成：
# 1. 添加 1004。
# 2. 删除 1002。
# 3. 打印列表长度。
# 4. 打印最后一个元素。

case_ids = ['1001','1002','1003']
case_ids.append('1004')
case_ids.remove('1002')
print(len(case_ids))
print(case_ids[-1])

# 创建一个案件字典 case，包含以下字段：
# Key	Value
# case_id	10001
# case_name	张某某盗窃案
# status	已结案
#
# 请完成以下任务：
# 1. 创建上述字典。
# 2. 将 status 修改为 执行中。
# 3. 新增一个字段 court，值为 北京市朝阳区人民法院。
# 4. 使用 get() 获取 court 字段。
# 5. 使用 get() 获取不存在的 judge 字段，如果不存在则返回 未知法官。


case_dic ={"case_id":"10001",
       "case_name":"张某某盗窃案",
       "status":"已结案"}
case_dic['status']="执行中"
case_dic['court']="北京市朝阳区人民法院"
print(case_dic.get("court"))
print(case_dic.get("judge","未知法官"))
print(case_dic)
# --------------------------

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

def count_closed_cases(cases):
    count = 0
    for case in cases:
        if case.get("status") == "已结案":
            count += 1
    return count




# 如何使用 json.dumps() 将字典转换成 JSON 字符串？
# json.dumps(字典)
#
#
# 如何使用 json.loads() 将 JSON 字符串转换回 Python 字典？
# json.loads(json字符串)
#
#
# Python 中的 True 转换成 JSON 后会变成什么？
# 会变成字符串 True