from learning.week02.day10save_messages import SessionManager

manager = SessionManager(
    "tests/agent_memory_final.db"
)

messages_001 = [
    {"role": "user", "content": "查询案件1001"}
]

messages_002 = [
    {"role": "user", "content": "查询案件1003"}
]

manager.save_messages("001", messages_001)
manager.save_messages("002", messages_002)

result_001 = manager.load_messages("001")
result_002 = manager.load_messages("002")

assert len(result_001) == 3
assert len(result_002) == 3

assert result_001[0]["content"] == "查询案件1001"
assert result_002[0]["content"] == "查询案件1003"

print("多会话隔离测试通过！")