"""根据工具名查找本地函数，校验参数并返回统一格式的执行结果。"""

from jsonschema import ValidationError, validate


def _failure(error: str, message: str) -> dict:
    return {"success": False, "error": error, "message": message, "data": None}


def dispatch_tool(
    tool_call: dict, tools: dict, tool_schemas: dict, cases: list[dict]
) -> dict:
    """只允许调用已注册的工具，案件列表由本地程序提供。"""
    name = tool_call["name"]
    if name not in tools:
        return _failure("tool_not_found", f"工具 {name} 不存在")

    # 先按模型看到的参数定义做校验，再由业务函数检查案件是否重复等规则。
    arguments = tool_call.get("arguments", {})
    try:
        validate(instance=arguments, schema=tool_schemas[name])
    except ValidationError as exc:
        return _failure("schema_validation_error", exc.message)

    try:
        result = tools[name](cases, **arguments)
    except TypeError as exc:
        return _failure("invalid_type", str(exc))
    except ValueError as exc:
        return _failure("invalid_argument", str(exc))

    return {
        "success": True,
        "error": None,
        "message": f"工具 {name} 执行成功",
        "data": result,
    }
