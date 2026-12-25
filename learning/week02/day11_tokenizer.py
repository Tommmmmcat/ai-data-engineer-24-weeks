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




if __name__ == "__main__":
    budget = calculate_history_budget(
        context_window=4096,
        system_tokens=500,
        tools_tokens=500,
        user_tokens=300,
        reserved_output=1000
    )

    
    print(budget)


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