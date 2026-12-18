# 1. 使用 try 尝试计算 a / b。
# 2. 使用 except 捕获除零异常。
# 3. 如果计算成功，返回计算结果。
# 4. 如果发生除零异常，打印 "不能除以零"。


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
# 从脚本位置定位仓库，启动目录变化时也能读写同一个文件。
file_path = Path(__file__).resolve().parents[2] / "outputs" / "day04" / "case.json"
file_path.parent.mkdir(parents=True, exist_ok=True)

# 将练习结果写入 outputs，避免覆盖 data/samples 里的原始样例。
with file_path.open("w", encoding="utf-8") as f:
    f.write(json_data)

# 读回刚写入的内容，确认序列化和反序列化能够配对。
with file_path.open("r", encoding="utf-8") as f:
    data_dic = json.loads(f.read())
print(data_dic.get("case_id"))
print(data_dic.get("status"))

# 判断文件是否存在，并打印文件名和后缀。
if file_path.exists():
    print(file_path.name, file_path.suffix)
else:
    print("文件不存在")
