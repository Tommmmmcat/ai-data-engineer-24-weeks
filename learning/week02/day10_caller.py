from case_management.agent import example_cases
from day10_agent import run_agent


if __name__ == '__main__':
    sessions = {}
    cases = example_cases()
    answer = run_agent(question="查询案件1001",
                       conversation_id="001",
                       sessions=sessions,
                       max_iterations=10,
                       cases=cases)
    print(answer)
    print("-----------------------------------------------------------------------------------------------------")
    answer2 = run_agent(
        question="创建案件1003,案件名称为偷窃案，案件状态为已完结",
        conversation_id="002",
        sessions=sessions,
        cases=cases,
    )
    print(answer2)
    print("-----------------------------------------------------------------------------------------------------")
    answer3 = run_agent(
        question="它的历史记录是什么？",
        conversation_id="001",
        sessions=sessions,
        cases=cases,
    )
    print(answer3)

