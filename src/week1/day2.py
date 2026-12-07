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
