# 1. 使用 try 尝试计算 a / b。
# 2. 使用 except 捕获除零异常。
# 3. 如果计算成功，返回计算结果。
# 4. 如果发生除零异常，打印 "不能除以零"。


def dividezero(a,b):
    try:
        return a / b
    except ZeroDivisionError:
        return '不能除以零'

print(dividezero(10, 2))
print(dividezero(10, 0))


# 1. 导入 json 模块。
# 2. 使用 json.dumps() 将字典转换为 JSON 字符串。
# 3. 使用 with open() 和 w 模式写入 case.json。
# 4. 再使用 with open() 和 r 模式读取文件。
# 5. 使用 json.loads() 将读取内容转换回 Python 字典。
# 6. 打印案件编号和案件状态。

import json
# from pathlib import Path

case = {
    "case_id": 10001,
    "case_name": "张某某盗窃案",
    "status": "已结案"
}

json_data = json.dumps(case)
with open('../file/case.json', 'w') as f:
    f.write(json_data)

# file_path = Path('../file/case.json')
# if file_path.exists():
with open('../file/case.json','r') as f:
    data = json.load(f)

print(data.get("case_id"))
print(data.get("status"))