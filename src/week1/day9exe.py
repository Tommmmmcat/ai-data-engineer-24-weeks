import os
from openai import OpenAI

# 创建客户端
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)

# 初始化消息列表，用于保存上下文
message_list = []

# 多轮对话
while True:
    content = input("请输入要询问的问题（输入 exit 退出）：")

    if content.lower() == "exit":
        break

    # 保存用户消息
    user_message = {
        "role": "user",
        "content": content
    }

    message_list.append(user_message)

    # 调用 DeepSeek API
    response = client.chat.completions.create(
        model="deepseek-flash",
        messages=message_list
    )

    # 获取 AI 回答
    assistant_content = response.choices[0].message.content

    print("AI：", assistant_content)

    # 保存 AI 回答
    message_list.append({
        "role": "assistant",
        "content": assistant_content
    })
