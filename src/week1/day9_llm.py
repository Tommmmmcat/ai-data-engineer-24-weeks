import os
from dotenv import load_dotenv
from openai import (
    AuthenticationError,
    RateLimitError,
    APITimeoutError,
    APIConnectionError,
    APIStatusError,
    OpenAI
)

load_dotenv()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)

message_list = []

while True:

    content = input("请输入问题，输入exit退出：")

    if content.lower() == "exit":
        break

    user_message = {
        "role": "user",
        "content": content
    }

    message_list.append(user_message)

    try:
        response = client.chat.completions.create(
            model="deepseek-flash",
            messages=message_list,
            timeout=30
        )

        assistant_content = response.choices[0].message.content

        print("AI：", assistant_content)
        print("结束原因：", response.choices[0].finish_reason)

        print("输入 Token：", response.usage.prompt_tokens)
        print("输出 Token：", response.usage.completion_tokens)
        print("总 Token：", response.usage.total_tokens)

        message_list.append({
            "role": "assistant",
            "content": assistant_content
        })

    except AuthenticationError:
        print("认证失败")
        message_list.pop()

    except RateLimitError:
        print("请求频率或额度受限")
        message_list.pop()

    except APITimeoutError:
        print("请求超时")
        message_list.pop()

    except APIConnectionError:
        print("网络连接失败")
        message_list.pop()

    except APIStatusError as e:
        print(f"API服务异常，状态码：{e.status_code}")
        message_list.pop()

    except Exception as e:
        print(f"其他未知异常：{e}")
        message_list.pop()

