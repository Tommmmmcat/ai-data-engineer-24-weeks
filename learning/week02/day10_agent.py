"""Day 10 练习：分步观察模型如何请求工具、接收结果并回答问题。"""

from case_management.agent import build_tool_message, example_cases
from case_management.config import create_client, get_model
from case_management.tools import llm_tools

from learning.week01.day06_main import main


def run_agent(question: str,conversation_id: str,sessions: dict,cases: list , max_iterations: int = 5) -> dict:
    # cases = example_cases()

    messages = sessions.setdefault(conversation_id, [])
    messages.append({
        "role": "user",
        "content": question
    })

    # messages = []
    # max_iterations = 5
    with create_client() as client:
        for step in range(max_iterations):
            # 1. 将工具描述发给模型。auto 允许模型自行决定是否需要调用工具。
            response = client.chat.completions.create(
                model=get_model(),
                messages=messages,
                tool_choice="auto",
                tools=llm_tools,
            )
            message = response.choices[0].message
            # print(f"当前是{step+1}次循环，llm返回消息为 {message.tool_calls}")
            if not message.tool_calls:
                # print(f"当前对话{conversation_id}的，记录为{sessions}" )
                # sessions[conversation_id] = messages
                # print(sessions)
                messages.append(message.model_dump(exclude_none=True))
                print(messages)
                return{ "success": True,"status":"completed","message": "Agent 执行成功","data": message.content}

            # 2. 保留模型发出的请求，下一轮才能将每条工具结果与原调用配对。
            messages.append(message.model_dump(exclude_none=True))

            # 3. 在 build_tool_message 中解析 JSON 参数，再由 dispatcher 校验并执行。
            #    每条结果都带有原调用的 ID，完整保留成功状态、错误信息和业务数据。
            for tool_call in message.tool_calls:
                tool_message = build_tool_message(tool_call, cases)
                messages.append(tool_message)


        else:
            return {
                "success": False,
                "status": "max_iterations_exceeded",
                "message": "Agent 已达到最大迭代次数",
                "data": None
            }


if __name__ == "__main__":
    sessions={}
    cases = example_cases()
    answer = run_agent(question="创建案件1003,案件名称为偷窃案，案件状态为已完结",
                       conversation_id="001",
                       sessions=sessions,
                       max_iterations=10,
                       cases=cases)
    print(answer)
    print("---------------------------------------------------------")
    answer2 = run_agent(
        question="它的历史记录是什么？",
        conversation_id="001",
        sessions=sessions,
        cases=cases,
    )
    print(answer2)

    # 查看完整会话
    print("-----------------------完整对话-----------------------------")
    print(sessions)
