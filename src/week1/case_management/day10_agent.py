"""Day 10 练习：分步观察模型如何请求工具、接收结果并回答问题。"""

if __package__:
    from .agent import MODEL, build_tool_message, create_client, example_cases
    from .tools import llm_tools
else:
    from agent import MODEL, build_tool_message, create_client, example_cases
    from tools import llm_tools


def main():
    cases = example_cases()
    messages = [{"role": "user", "content": "帮我查询案件1001"}]

    with create_client() as client:
        # 1. 将工具描述发给模型。auto 允许模型自行决定是否需要调用工具。
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tool_choice="auto",
            tools=llm_tools,
        )
        message = response.choices[0].message
        if not message.tool_calls:
            print(message.content)
            return

        # 2. 保留模型发出的请求，下一轮才能将每条工具结果与原调用配对。
        messages.append(message.model_dump(exclude_none=True))

        # 3. 在 build_tool_message 中解析 JSON 参数，再由 dispatcher 校验并执行。
        #    每条结果都带有原调用的 ID，完整保留成功状态、错误信息和业务数据。
        for tool_call in message.tool_calls:
            tool_message = build_tool_message(tool_call, cases)
            messages.append(tool_message)

        # 4. 将用户问题、工具调用和执行结果一起发给模型，生成最终回答。
        final_response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
        )
        print(final_response.choices[0].message.content)


if __name__ == "__main__":
    main()
