import os
import sqlite3
import json
from pathlib import Path


# DB_PATH = "tests/agent_memory.db"
class SessionManager:
    def __init__(self, db_path: str):
        self.db_path = Path(db_path)
        if os.path.exists(db_path):
            self.db_path.parent.mkdir(parents=True, exist_ok=True)
            self.db_path = db_path
        self.init_db(db_path)


    def init_db(self, db_path: str):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()



    def save_messages(conversation_id:str, messages:list) -> int:
        # 第一步：判断是否有消息需要保存

        if not messages:
            return 0

            # 第二步：连接数据库
        conn = sqlite3.connect(DB_PATH)

        try:
            cursor = conn.cursor()
           # 第三步：遍历 messages
            for message in messages:

            # TODO 1：将 message 转换成 JSON 字符串
                message_json = json.dumps(message)

            # TODO 2：执行 INSERT
            # 保存 conversation_id 和 message_json

                cursor.execute(
                "INSERT INTO conversation_messages (conversation_id,message_json)VALUES (?,?)",(conversation_id,message_json) )
            # TODO 3：提交事务
            conn.commit()
            # 返回本次保存的消息数量
            return len(messages)

        except Exception:
            # TODO 4：发生异常时回滚
            conn.rollback()
            raise

        finally:
            # TODO 5：关闭连接
            conn.close()
            pass

    if __name__ == "__main__":
        messages = [
            {"role": "user", "content": "查询案件1001"},
            {"role": "assistant", "content": "案件A已结案"}
        ]

        count = save_messages("001", messages)
        print(count)