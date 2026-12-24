
import sqlite3
import json
from pathlib import Path


# DB_PATH = "tests/agent_memory.db"
class SessionManager:
    def __init__(self, db_path: str):
        # TODO 1：保存数据库路径
            self.db_path = Path(db_path)
            self.db_path.parent.mkdir(parents=True, exist_ok=True)
        # TODO 2：初始化数据库
            self.init_db()


    def init_db(self):
        # TODO 3：创建数据库连接
        conn = sqlite3.connect(self.db_path)
        try:
            cursor = conn.cursor()
            # TODO 4：创建 conversation_messages 表
            cursor.execute("""CREATE TABLE IF NOT EXISTS conversation_messages (
                               id INTEGER primary key autoincrement,
                               conversation_id TEXT not null,
                               message_json  TEXT not null,
                               created_at   TEXT default CURRENT_TIMESTAMP)""")
            # TODO 5：提交事务并关闭连接
            conn.commit()
        except :
            conn.rollback()
            raise
        finally:
            conn.close()


    def save_messages(self,conversation_id:str, messages:list) -> int:
        # 第一步：判断是否有消息需要保存

        if not messages:
            return 0
            # 第二步：连接数据库
        conn = sqlite3.connect(self.db_path)

        try:
            cursor = conn.cursor()
           # 第三步：遍历 messages
            for message in messages:

            # TODO 1：将 message 转换成 JSON 字符串
                message_json = json.dumps(message,ensure_ascii=False)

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

    def load_messages(self,conversation_id: str):
        conn = sqlite3.connect(self.db_path)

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
        except:
            raise
        finally:
            conn.close()


if __name__ == "__main__":
    manager = SessionManager("tests/agent_memory.db")

    messages = manager.load_messages("001")

    print(type(messages))
    # <class 'list'>

    if messages:
        print(type(messages[0]))
    else:
        print("当前会话没有历史记录")
    # <class 'dict'>