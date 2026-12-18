import json
# from json import JSONDecodeError
from pathlib import Path



def load_cases(file_path: Path) -> list[dict]:
    file=Path(file_path)
    data_list: list[dict] = []
    try:
        if file.exists():
            with open(file_path,'r',encoding='utf-8') as f:
                data_list = json.load(f)
        else:

            return []
    except json.JSONDecodeError:
            print("Json格式错误")

    return data_list



def save_cases(cases: list[dict], file_path: Path) -> None:
    file = Path(file_path)
    # 1. 获取父目录
    # 2. 判断父目录是否存在
    if file.parent.exists() == False:
       # 3.不存在则创建
        file.parent.mkdir(parents=True, exist_ok=True)
    try:
        #4. 打开文件
        with open(file_path, 'w', encoding='utf-8')as f:
            # 5. 写入 JSON
            json.dump(cases,f,ensure_ascii=False,indent=4)
    except FileNotFoundError("文件不存在"):
        print("文件不存在")



