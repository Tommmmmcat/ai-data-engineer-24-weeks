from learning.week02.day10save_messages import SessionManager

manager = SessionManager(
    "tests/agent_memory_final.db"
)

messages = manager.load_messages("001")
print(messages)

