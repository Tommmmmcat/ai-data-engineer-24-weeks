# 定义一个 Case 类。
#
# 要求：
# 1. 使用 class 定义类。
# 2. 使用 __init__() 初始化方法。
# 3. 接收三个参数：case_id、case_name、status。
# 4. 使用 self 保存三个属性。
# 5. 创建一个案件对象 case1。
# 6. 打印案件编号、名称和状态。
class Case:
    def __init__(self,case_id,case_name,status ):
        self.case_id = case_id
        self.case_name = case_name
        self.status = status

    def show_info(self):
        print(self.case_id)
        print(self.case_name)
        print(self.status)

    def update_status(self,new_status):
        self.status = new_status

case1 = Case(10001, "案件A", "已结案")

case1.update_status("执行中")

case1.show_info()