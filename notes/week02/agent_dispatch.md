# Week 1 工具调度练习

保留重构前的 agent.py，用于对比加入 JSON Schema 校验前后的实现。当前调度逻辑见 [dispatcher.py](../../projects/case_management/src/case_management/dispatcher.py)。

```python
# from os import name
#
from case import find_case_tool,create_case,find_case
from jsonschema import validate, ValidationError
from tools import find_case_info,create_case_info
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

tool_schemas = {
    "find_case":find_case_info["parameters"],
    "create_case":create_case_info["parameters"]
}


tool_call2 = {
    'name': 'test',
    'arguments': {
        'case_id': 1001,
        'include_history': False
    }
}

# print(tool_call["name"])
# print(tool_call["arguments"].get("case_id"))
# print(tool_call["arguments"].get("include_history"))

# try:
#     tool = tools[tool_call2['name']]
# except KeyError as e:
#     print(f"{tool_call2['name']}工具不存在")
#     raise





# result = tool(cases, **tool_call['arguments'])
# print(result)

# tool_call_worng_input = {
#     "name": "find_case",
#     "arguments": {
#         "case_id": -1,
#         "include_history": False
#     }
# }
#
# # 获取函数
# try:
#     tool= tools[tool_call_worng_input['name']]
# except KeyError as e:
#     print(f"{tool_call_worng_input['name']}不存在")
#     raise KeyError
# #调用函数
# try:
#     result = tool(cases,**tool_call_worng_input["arguments"])
# except ValueError as e:
#     print(e)
#     raise

# tool_call_missing = {
#     "name": "delete_case",
#     "arguments": {}
# }
#
#
# try:
#     tool= tools[tool_call_missing['name']]
# except KeyError as e:
#     print(f"{tool_call_missing['name']}不存在")
#     raise
# #调用函数
# try:
#     result = tool(cases,**tool_call_missing["arguments"])
# except ValueError as e:
#     print(e)
#     raise


def dispatch_tool_old(tool_call: dict, tools: dict, cases: list[dict]) -> dict:
    # 1. 获取工具名称
    try:
        # 2. 尝试从 tools 中获取工具
        tool=tools[tool_call["name"]]
    except KeyError as e:
        print(e)
    # 3. 如果工具不存在，返回以下结构
        return {
            "success": False,
            "error": "tool_not_found",
            "message": f"工具 {tool_call['name']} 不存在",
            "data": None
        }
    try:
        # 4. 如果工具存在，暂时返回一个表示工具已找到的结果
        result = tool(cases, **tool_call['arguments'])
    except TypeError as e:
        print(e)
        return {
            "success": False,
            "error": "invalid_type",
            "message": str(e),
            "data": None
    }
    except ValueError as e:
        print(e)
        return {
            "success": False,
            "error": "invalid_argument",
            "message": str(e),
            "data": None
        }
    return {
            "success": True,
            "error": None,
             "message": f"工具 {tool_call['name']} 执行成功",
            "data": result
        }


tool_call_testA = {
    "name": "find_case",
    "arguments": {
        "case_id": 1001,
        "include_history": False
    }
}

tool_call_testB = {
    "name": "delete_case",
    "arguments": {}
}

tool_call_testC = {
    "name": "find_case",
    "arguments": {
        "case_id": -1,
        "include_history": False
    }
}
tool_call_testD = {
    "name": "find_case",
    "arguments": {
        "case_id": "abc",
        "include_history": False
    }
}

# print (dispatch_tool(tool_call_testA, tools, cases))
#
# print (dispatch_tool(tool_call_testB, tools, cases))
#
# print (dispatch_tool(tool_call_testC, tools, cases))
#
# print (dispatch_tool(tool_call_testD, tools, cases))

#
# tool_call_test = {
#     "name": "find_case",
#     "arguments": {
#         "case_id": 1001,
#         "include_history": False
#     }
# }
#
# tool_call_test_wrong = {
#     "name": "find_case",
#     "arguments": {
#         "case_id": -1,
#         "include_history": False
#     }
# }
#
# tool_call_test_type = {
#     "name": "find_case",
#     "arguments": {
#         "case_id": "abc",
#         "include_history": False
#     }
# }
#
# try:
#     validate(
#         instance=tool_call_test_type["arguments"],
#         schema=find_case_info["parameters"]
#     )
#     print("参数校验通过")
#
# except ValidationError as e:
#     print(f"参数校验失败：{e.message}")

def dispatch_tool(tool_call: dict, tools: dict,
                  tool_schemas: dict, cases: list[dict]) -> dict:
    # 1. 获取工具名称
    try:
        # 2. 尝试从 tools 中获取工具
        tool=tools[tool_call["name"]]
    except KeyError as e:
        print(e)
    # 3. 如果工具不存在，返回以下结构
        return {
            "success": False,
            "error": "tool_not_found",
            "message": f"工具 {tool_call['name']} 不存在",
            "data": None
        }
    try:
        validate(
            instance = tool_call['arguments'],
            schema = tool_schemas[tool_call["name"]]
        )
        print("参数校验成功")
    except ValidationError as e:
        print(f"参数校验失败：{e.message}")
        return {
            "success": False,
            "error": "schema_validation_error",
            "message": e.message,
            "data": None
        }

    try:
        result = tool(cases, **tool_call['arguments'])
    except TypeError as e:
        print(e)
        return {
            "success": False,
            "error": "invalid_type",
            "message": str(e),
            "data": None
    }
    except ValueError as e:
        print(e)
        return {
            "success": False,
            "error": "invalid_argument",
            "message": str(e),
            "data": None
        }
    return {
            "success": True,
            "error": None,
             "message": f"工具 {tool_call['name']} 执行成功",
            "data": result
        }

tool_call_create = {
    "name": "create_case",
    "arguments": {
        "case_id": 1002,
        "case_name": "案件B",
        "status": "执行中"
    }
}


# print (dispatch_tool(tool_call_testA, tools, tool_schemas, cases))
#
# print (dispatch_tool(tool_call_testB, tools, tool_schemas, cases))
#
# print (dispatch_tool(tool_call_testC, tools, tool_schemas, cases))
#
# print (dispatch_tool(tool_call_testD, tools,tool_schemas, cases))
#
# print(dispatch_tool(
#     tool_call=tool_call_create,
#     tools=tools,
#     tool_schemas=tool_schemas,
#     cases=cases))
# print(cases)
```
