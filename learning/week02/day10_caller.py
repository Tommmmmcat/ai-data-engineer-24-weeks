from day10_agent import run_agent


if __name__ == '__main__':
    messages = "请帮我查询1001"
    answer =  run_agent(messages,3)

    print(answer)