# from os import name
#
from case import find_case_tool,create_case,find_case


cases = [
    {
        "case_id": 1001,
        "case_name": "案件A",
        "status": "已结案",
        "history": ["立案", "审理中", "已结案"]
    }
]

tools = {
    "find_case":find_case_tool,
    "create_case":create_case
}

tool_call = {
    'name': 'find_case',
    'arguments': {
        'case_id': 1001,
        'include_history': False
    }
}

# print(tool_call["name"])
# print(tool_call["arguments"].get("case_id"))
# print(tool_call["arguments"].get("include_history"))

tool = tools[tool_call['name']]
result = tool(cases,**tool_call['arguments'])
print (result)