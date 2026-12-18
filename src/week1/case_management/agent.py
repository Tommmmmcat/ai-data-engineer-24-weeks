"""案件 Agent 主程序。可直接运行，也可以导入 run_agent 处理单次请求。"""

import json
import os

from dotenv import load_dotenv
from openai import OpenAI

if __package__:
    from .dispatcher import dispatch_tool
    from .tools import llm_tools, tool_schemas, tools
else:
    from dispatcher import dispatch_tool
    from tools import llm_tools, tool_schemas, tools

MODEL = "deepseek-flash"


def create_client() -> OpenAI:
    """运行时再读取密钥，导入模块和离线测试时无需连接模型。"""
    load_dotenv()
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        raise RuntimeError("请在环境变量或 .env 中设置 DEEPSEEK_API_KEY")
    return OpenAI(api_key=api_key, base_url="https://api.deepseek.com", timeout=30)


def example_cases() -> list[dict]:
    """每次演示使用独立的内存数据，避免改动磁盘上的案件。"""
    return [
        {
            "case_id": 1001,
            "case_name": "案件A",
            "status": "已结案",
            "history": ["立案", "审理中", "已结案"],
        }
    ]


def build_tool_message(tool_call, cases: list[dict]) -> dict:
    """把模型的工具调用转换为本地请求，再将完整结果关联到调用 ID。"""
    try:
        arguments = json.loads(tool_call.function.arguments)
    except json.JSONDecodeError:
        result = {
            "success": False,
            "error": "invalid_json",
            "message": "工具参数不是有效的 JSON",
            "data": None,
        }
    else:
        request = {"name": tool_call.function.name, "arguments": arguments}
        result = dispatch_tool(request, tools, tool_schemas, cases)

    return {
        "role": "tool",
        "tool_call_id": tool_call.id,
        "content": json.dumps(result, ensure_ascii=False),
    }


def run_agent(question: str, cases: list[dict], client: OpenAI) -> str:
    """处理一个问题，工具对案件的修改保留在调用方传入的列表中。"""
    messages = [{"role": "user", "content": question}]
    response = client.chat.completions.create(
        model=MODEL, messages=messages, tools=llm_tools, tool_choice="auto"
    )
    message = response.choices[0].message
    if not message.tool_calls:
        return message.content or ""

    # 同一轮可能有多条调用，每条都需要一条 ID 对应的结果。
    messages.append(message.model_dump(exclude_none=True))
    for tool_call in message.tool_calls:
        messages.append(build_tool_message(tool_call, cases))

    final_response = client.chat.completions.create(model=MODEL, messages=messages)
    return final_response.choices[0].message.content or ""


if __name__ == "__main__":
    with create_client() as client:
        print(run_agent("帮我查询案件1001", example_cases(), client))
