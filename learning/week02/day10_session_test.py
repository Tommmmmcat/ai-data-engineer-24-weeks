
from learning.week02.day10save_messages import SessionManager

manager =   SessionManager("tests/agent_memory.db")

# 测试会话001
messages_001 = [
    {"role": "user", "content": "查询案件1001"}
]

# 测试会话002
messages_002 = [
    {"role": "user", "content": "查询案件1003"}
]

# 分别保存
manager.save_messages("001", messages_001)
manager.save_messages("002", messages_002)

# 分别读取
result_001 = manager.load_messages("001")
result_002 = manager.load_messages("002")

print(result_001)
print(result_002)