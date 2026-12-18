"""交互式案件管理入口。退出时将案件保存到本地。"""

from pathlib import Path

from case_management.case import (
    count_closed_cases,
    create_case,
    find_case,
    update_case_status,
)
from case_management.config import CASES_FILE
from case_management.storage import load_cases, save_cases


def main(file: Path = CASES_FILE):
    cases = load_cases(file)
    while True:
        print('==== 法院案件管理系统 ====')
        print("1. 创建案件")
        print("2. 查询案件")
        print("3. 修改案件状态")
        print("4. 统计已结案案件")
        print("0. 退出系统")
        option = input()

        if option == '1':
            try:
                print('请输入案件代码')
                case_id = int(input())
                print('请输入案件名称')
                case_name = input()
                print('请输入案件状态')
                status = input()
                new_case = create_case(cases,case_id,case_name,status)
                if new_case is not None:
                    print(f'案件编码为{new_case.get("case_id")}的案件创建成功')
            except ValueError as e:
                print(e)
        elif option == '2':
            try:
                print("请输入要查询的案件代码")
                find_case_id = int(input())
                case = find_case(cases,find_case_id)
                if case is None:
                    print('当前案件未找到')
                else:
                    print(case)
            except ValueError as e:
                print('输入类型错误')
        elif option == '3':
            try:
                print("请输入要更改状态的案件代码")
                update_case_id=int(input())
                print("请输入新的案件状态")
                new_case_statu = input()
                # is_updated = False
                is_updated = update_case_status(cases, update_case_id, new_case_statu)

                if is_updated:
                    print('修改成功')
                else:
                    print("修改失败")
            except ValueError as e:
                print(e)
        elif option == '4':
            counter = count_closed_cases(cases)
            print(f"当前{counter}个案件已结案")
        elif option not in ['0','1','2','3','4']:
            print("请输入列表中的功能项")
        elif option == '0':
            save_cases(cases, file)
            break


if __name__ == '__main__':
    main()
