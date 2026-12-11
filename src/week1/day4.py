# 1. 使用 try 尝试计算 a / b。
# 2. 使用 except 捕获除零异常。
# 3. 如果计算成功，返回计算结果。
# 4. 如果发生除零异常，打印 "不能除以零"。
from encodings import utf_8

# from IPython.testing.tools import full_path


def dividezero(a,b):

    try:
        return (a / b)
    except ZeroDivisionError:
        return None

def showAnswer(a):
    if a is None:
        print("不能除以零")
    else:
        print(a)

showAnswer(dividezero(10, 2))
showAnswer(dividezero(10, 0))


# 1. 导入 json 模块。
# 2. 使用 json.dumps() 将字典转换为 JSON 字符串。
# 3. 使用 with open() 和 w 模式写入 case.json。
# 4. 再使用 with open() 和 r 模式读取文件。
# 5. 使用 json.loads() 将读取内容转换回 Python 字典。
# 6. 打印案件编号和案件状态。

import json
from pathlib import Path

case = {
    "case_id": 10001,
    "case_name": "张某某盗窃案",
    "status": "已结案"
}

json_data = json.dumps(case,ensure_ascii=False)
file_path = Path('../file/case.json')


file_path.parent.mkdir(parents=True, exist_ok=True)

# 1. 检查父目录是否存在
if file_path.parent.exists():
    with open('../file/case.json','w',encoding='utf-8') as f:
        f.write(json_data)
# 2. 如果不存在，应该怎么处理？
else:
    file_path.mkdir(parents=True,exist_ok=True)
# 3. 将 JSON 字符串写入文件
    with open('../file/case.json','w',encoding='utf-8') as f:
        f.write(json_data)
# 4. 从文件读取 JSON 字符串
# 5. 使用 json.loads() 转换为字典
data_dic = json.loads(json_data)
# 6. 打印案件编号和状态

print(data_dic.get("case_id"))
print(data_dic.get("status"))


# 导入 Path。
# 创建一个指向 case.json 的路径对象。
# 判断文件是否存在。
# 如果存在，打印文件名称和后缀。
# 如果不存在，打印 "文件不存在"。

from pathlib import Path
# parent = Path('../file/case.json').resolve().parent
# file_name = 'case.json'
case_file_path = Path('C:\\Users\\BT13657\\Documents\\ai-data-engineer-24-weeks\\src\\file\\case.json')

if case_file_path.exists():
    print(case_file_path.name+' '+case_file_path.suffix)
else:
    print('文件不存在')


with open('../file/case.json', 'r', encoding='utf-8') as f:
    # 请修改这里
    data_dic=json.loads(f.read())