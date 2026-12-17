import os
from openai import OpenAI


# 创建客户端
client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)

message_list=[]
# 获取回答
while True:
    content = input("请输入要询问的问题，如果你想退出请输入exit")
    user_message={
            "role": "user",
            "content": content
        }

    message_list.append(user_message)
    response = client.chat.completions.create(
        model="deepseek-flash",
        messages=message_list
    )
    assistant_content = response.choices[0].message.content
    print("AI：", assistant_content)

    print("输入 Token：", response.usage.prompt_tokens)
    print("输出 Token：", response.usage.completion_tokens)
    print("总 Token：", response.usage.total_tokens)

    print(response.choices[0].message.content)
    message_list.append(
        {
        "role": "assistant",
        "content": assistant_content
    })
    if content.lower() == "exit":
        break



