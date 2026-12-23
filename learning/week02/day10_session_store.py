import json
import sqlite3
from day10_agent import run_agent
from case_management.agent import example_cases

DB_PATH = "tests/agent_memory.db"

def load_messages(conversation_id: str):
    conn = sqlite3.connect(DB_PATH)
    try:
        cursor = conn.cursor()
        message_list = []
        # 第一步：查询指定会话的 message_json
        # TODO
        cursor.execute(
            "SELECT message_json FROM conversation_messages WHERE conversation_id = ? ORDER BY id",
            (conversation_id,)
        )
        messages = cursor.fetchall()

        # 第二步：获取查询结果
        # TODO
        for item in messages:
        # 第三步：遍历查询结果
        # TODO
        # 第四步：将 JSON 字符串恢复成 Python 对象
        # TODO
        # print(messages)
            message_list.append(json.loads(item[0]))
        # message_list = json.loads(messages)
        return message_list
    finally:
        conn.close()


if __name__ == '__main__':
    histrory_message = load_messages(conversation_id="001")
    print(histrory_message)

# cursor = conn.cursor()

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS conversation_messages (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     conversation_id TEXT NOT NULL,
#     message_json TEXT NOT NULL,
#     created_at TEXT DEFAULT CURRENT_TIMESTAMP
# )
# """)

# cursor.execute("SELECT * FROM conversation_messages")
# print(cursor.fetchall())

# sessions = {}
# cases = example_cases()
# conversation_id ="001"
# answer = run_agent(question="查询案件1001",
#                    conversation_id=conversation_id,
#                    sessions=sessions,
#                    max_iterations=10,
#                    cases=cases)
#
# cursor.execute("delete from conversation_messages where conversation_id = ? ", (conversation_id,))
#
# for item in sessions:
#     for session in sessions[item]:
#         cursor.execute("insert into conversation_messages(conversation_id,message_json) values (?,?)",(conversation_id,json.dumps(session,ensure_ascii=False)))
#
#
# # cursor.execute("select * from conversation_messages")
# print(cursor.fetchall())
# # print(sessions['001'])
# conn.commit()
# conn.close()