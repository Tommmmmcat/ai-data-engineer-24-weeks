import tiktoken

encoding = tiktoken.get_encoding("cl100k_base")
def count_tokens(text: str) -> int:
    # TODO 1：获取 Tokenizer
    # TODO 2：将文本转换为 Token
    tokens = encoding.encode(text)
    # TODO 3：返回 Token 数量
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

def calculate_history_budget(
    context_window: int,
    system_tokens: int,
    tools_tokens: int,
    user_tokens: int,
    reserved_output: int
) -> int:
    # TODO：计算剩余可用 Token
    history_budget = context_window - system_tokens-tools_tokens-user_tokens-reserved_output
    return history_budget

def trim_messages(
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
        current_tokens = count_tokens(content)
    # TODO 5：判断加入当前消息是否超过预算
        if token_counter + current_tokens > max_tokens:
            break
        token_counter += current_tokens
    # TODO 6：如果超过预算，停止遍历
        message_list.append(message)
    # TODO 7：返回按原始顺序排列的消息
    return list(reversed(message_list))




if __name__ == "__main__":
    messages = [
        {"role": "user", "content": "你好"},
        {"role": "assistant", "content": "你好，有什么可以帮你？"},
        {"role": "user", "content": "查询案件1001"},
        {"role": "assistant", "content": "案件1001已经结案"},
        {"role": "user", "content": "查询案件1003"},
        {"role": "assistant", "content": "案件1003已经结案"}
    ]

    result = trim_messages(messages, max_tokens=30)

    print("裁剪结果：")
    print(result)

    print("裁剪前 Token：", count_messages_tokens(messages))
    print("裁剪后 Token：", count_messages_tokens(result))

    assert count_messages_tokens(result) <= 30
    assert result == messages[-len(result):] if result else True
    # 测试1：空消息
    assert trim_messages([], 30) == []

    # 测试2：零预算
    assert trim_messages(messages, 0) == []

    # 测试3：最后一条消息的精确预算
    last_message = messages[-1]
    last_tokens = count_tokens(last_message["content"])

    assert trim_messages(messages, last_tokens) == [last_message]

    # 测试4：预算少一个 Token
    assert trim_messages(messages, last_tokens - 1) == []

    # 测试5：最近两条消息
    last_two = messages[-2:]
    last_two_tokens = sum(
        count_tokens(item.get("content") or "")
        for item in last_two
    )

    assert trim_messages(messages, last_two_tokens) == last_two

    print("Day 11 历史消息裁剪测试全部通过！")


    # budget = calculate_history_budget(
    #     context_window=4096,
    #     system_tokens=500,
    #     tools_tokens=500,
    #     user_tokens=300,
    #     reserved_output=1000
    # )
    #
    #
    # print(budget)


    # print(count_tokens("hello world"))
    #
    #
    # messages = [
    #     {"role": "user", "content": "查询案件1001"},
    #     {"role": "assistant", "content": "案件A已结案"},
    #     {"role": "user", "content": "它的历史记录是什么？"}
    # ]
    #
    # print(count_messages_tokens(messages))

# # 获取一个 Tokenizer
# encoding = tiktoken.get_encoding("cl100k_base")
#
# text = "帮我查询案件1001"
#
# # 将文本转换为 Token
# tokens = encoding.encode(text)
#
# # 输出 Token 信息
# print("原始文本：", text)
# print("Token 列表：", tokens)
# print("Token 数量：", len(tokens))
#
# # 将 Token 还原成文本
# decoded_text = encoding.decode(tokens)
#
# print("还原文本：", decoded_text)