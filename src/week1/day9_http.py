import requests
from openai import OpenAI
# response = requests.get(
#     "https://httpbin.org/get",
#     timeout=10
# )
#
# print("状态码：", response.status_code)
#
# print("响应内容：", response.text)
#
# print("JSON数据：", response.json())

url = "https://httpbin.org/post"

new_case = {
    "case_id": 1002,
    "case_name": "案件B",
    "status": "执行中"
}

response = requests.post(
    url,
    json=new_case,
    timeout=10
)

response_json = requests.post(url, json=new_case)
response_data = requests.post(url, data=new_case)

print("JSON提交：", response_json.json())
print("DATA提交：", response_data.json())

