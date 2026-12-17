from case import find_case_tool,create_case

tools = {}
tools["find_case"] = find_case_tool
tools["create_case"] = create_case



cases = [
    {
        "case_id": 1001,
        "case_name": "案件A",
        "status": "已结案"
    }
]

def get_tool(tool_name: str):
    # 1. 判断工具名称是否存在于 tools 字典
    if tool_name in tools:
    # 2. 如果存在，返回对应的函数
        return tools[tool_name]
    # 3. 如果不存在，抛出 KeyError
    else:
        raise KeyError(f"{tool_name} 不存在")

tool = get_tool("find_case")
result = tool(cases,1001)
print(result)

tool2 = get_tool("create_case")
case_new = tool2(cases,1002,"案件B","执行中")
print(case_new)
try:
    get_tool("delete_case")
except KeyError as e:
    print(e)

# find_case_info = {
#     "name": "find_case",
#     "description": "找到并返回案件信息 如果没有找到则返回None",
#     "parameters": {
#         "case_id": "integer"
#     }
# }

find_case_info = {
    "name": "find_case",
    "description": "根据案件编号查询案件信息。如果案件不存在，返回 None",
    "parameters": {
        "type": "object",
        # 参数整体的数据类型
        "properties": {
            # 在这里补充 JSON Schema
            "case_id": {
                "type": "integer",
                "minimum": 1,
                "description": "输入的案件代码"
            },
            "include_history": {
                "type": "boolean",
                "description": "是否查询历史记录"
            }
        },
        "required": ["case_id"]
    }

}


create_case_info = {
    "name": "create_case",
    "description": "使用提供的案件信息创建案件。如果案件不存在，返回 None",
    "parameters": {
        # 参数整体的数据类型
        "type": "object",
        # 参数属性定义
        "properties": {
            # 把你已经写对的 case_id 放到这里
            "case_id": {
                "type": "integer",
                "minimum": 1,
                "description": "输入的案件代码"
            },
            "case_name": {
                "type": "string",
                "description": "案件名称"
            },
            "status": {
                "type": "string",
                "description": "案件状态"
            }
        },
        # 必填参数
        "required": ["case_id","case_name","status"]
    }
}

