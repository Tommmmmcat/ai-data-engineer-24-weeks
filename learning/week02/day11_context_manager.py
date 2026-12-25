import tiktoken


class ContextManager:
    def __init__(self,context_window: int):
        self.context_window = context_window
        self.encoding = tiktoken.get_encoding("cl100k_base")

    def count_tokens(self,text: str) -> int:
        tokens = self.encoding.encode(text)
        return len(tokens)

    def count_messages_tokens(messages: list[dict]) -> int:
        total_tokens = 0

        # TODO 1：遍历 messages
        for message in messages:
            # TODO 2：获取当前消息的 content
                text = message.get("content") or ""
            # TODO 3：调用 count_tokens() 计算 Token 数量
                total_tokens+=count_tokens(text)
        # TODO 5：返回总 Token 数量
        return total_tokens

    def calculate_history_budget(self,
            system_tokens: int,
            tools_tokens: int,
            user_tokens: int,
            reserved_output: int
    ) -> int:
        # TODO：计算剩余可用 Token
        history_budget = self.context_window - system_tokens - tools_tokens - user_tokens - reserved_output
        return history_budget

    def trim_messages(
            self,
            messages: list[dict],
            max_tokens: int
    ) -> list[dict]:
        if max_tokens < 0:
            raise ValueError("max_tokens 不能小于 0")
        # TODO 1：初始化 Token 计数器
        token_counter = 0
        # TODO 2：初始化用于保存结果的列表
        message_list = []
        # TODO 3：从最近的消息开始遍历
        for message in reversed(messages):
            # TODO 4：计算当前消息的 Token 数量
            content = message.get("content") or ""
            current_tokens = self.count_tokens(content)
            # TODO 5：判断加入当前消息是否超过预算
            if token_counter + current_tokens > max_tokens:
                break
            token_counter += current_tokens
            # TODO 6：如果超过预算，停止遍历
            message_list.append(message)
        # TODO 7：返回按原始顺序排列的消息
        return list(reversed(message_list))

if __name__ == "__main__":
    manager = ContextManager(4096)

    budget = manager.calculate_history_budget(
        system_tokens=500,
        tools_tokens=500,
        user_tokens=300,
        reserved_output=1000
    )

    print("历史预算：", budget)

    messages = [
        {"role": "user", "content": "你好"},
        {"role": "assistant", "content": "你好，有什么可以帮你？"},
        {"role": "user", "content": "查询案件1001"},
        {"role": "assistant", "content": "案件1001已经结案"},
        {"role": "user", "content": "查询案件1003"},
        {"role": "assistant", "content": "案件1003已经结案"}
    ]

    result = manager.trim_messages(messages, 30)

    print("裁剪结果：", result)
    print(
        "Token 总数：",
        sum(manager.count_tokens(m.get("content") or "") for m in result)
    )