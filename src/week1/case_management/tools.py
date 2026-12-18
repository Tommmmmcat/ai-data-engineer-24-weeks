"""集中管理工具函数、提供给模型的描述和本地校验规则。"""

if __package__:
    from .case import create_case, find_case_tool
else:
    from case import create_case, find_case_tool


find_case_info = {
    "name": "find_case",
    "description": "根据案件编号查询案件信息。如果案件不存在，返回 None",
    "parameters": {
        "type": "object",
        "properties": {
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
    "description": "使用提供的案件信息创建案件，案件编号不能重复",
    "parameters": {
        "type": "object",
        "properties": {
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
        "required": ["case_id", "case_name", "status"]
    }
}


# 每个工具只注册一次，确保模型看到的名称与本地函数、校验规则一致。
_registry = (
    (find_case_info, find_case_tool),
    (create_case_info, create_case),
)
tools = {info["name"]: func for info, func in _registry}
llm_tools = [{"type": "function", "function": info} for info, _ in _registry]
tool_schemas = {info["name"]: info["parameters"] for info, _ in _registry}


def get_tool(tool_name: str):
    if tool_name not in tools:
        raise KeyError(f"{tool_name} 不存在")
    return tools[tool_name]
