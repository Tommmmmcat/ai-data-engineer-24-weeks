from learning.week02.day10save_messages import SessionManager
from learning.week02.day11_context_manager import ContextManager



def is_tool_result_matched(
    assistant_message: dict,
    tool_message: dict
) -> bool:
    tool_call_ids = []
    # TODO 1：获取 Assistant 中的 tool_calls
    tool_call_list = assistant_message['tool_calls']
    # TODO 2：提取所有工具调用的 id
    for tool_call in tool_call_list:
        tool_call_ids.append(tool_call['id'])
    # TODO 3：获取 Tool 消息中的 tool_call_id
    call_id = tool_message['tool_call_id']
    # TODO 4：判断两个 ID 是否匹配
    return call_id in tool_call_ids




def has_all_tool_results(
    assistant_message: dict,
    tool_messages: list[dict]
) -> bool:

    # TODO 1：获取 Assistant 的所有 tool_call ID

    # TODO 2：遍历所有 tool_messages

    # TODO 3：提取每条 Tool 消息的 tool_call_id

    # TODO 4：判断每个工具调用是否都有对应结果

    pass




# # 第一步：初始化两个管理器
# session_manager = SessionManager(
#     "tests/agent_memory_final.db"
# )
#
# context_manager = ContextManager(
#     context_window=4096
# )
#
#
# # 第二步：从数据库读取历史消息
# history_messages = session_manager.load_messages("001")
# test_messages = [
#     {"role": "user", "content": "查询案件1001"},
#     {"role": "assistant", "content": "案件1001已经结案"},
#     {"role": "user", "content": "查询案件1003"},
#     {"role": "assistant", "content": "案件1003已经结案"}
# ]
# tool_messages = [
#     {
#         "role": "user",
#         "content": "查询案件1001"
#     },
#     {
#         "role": "assistant",
#         "content": None,
#         "tool_calls": [
#             {
#                 "id": "call_123",
#                 "type": "function",
#                 "function": {
#                     "name": "find_case",
#                     "arguments": '{"case_id": 1001}'
#                 }
#             }
#         ]
#     },
#     {
#         "role": "tool",
#         "tool_call_id": "call_123",
#         "content": '{"case_id": 1001, "status": "已结案"}'
#     },
#     {
#         "role": "assistant",
#         "content": "案件1001已经结案"
#     }
# ]
#
#
#
# #
# # print(history)
# #
# #
# #
# #
# # print("完整历史消息：")
# # print(history_messages)
# #
# history_budget = context_manager.calculate_history_budget(
#     system_tokens=500,
#     tools_tokens=500,
#     user_tokens=300,
#     reserved_output=1000
# )
# # current_list =  context_manager.trim_messages(history_messages,history_budget)
# # print(current_list)
# # print(len(current_list))
#
# session_manager.save_messages(
#     "day11_test_001",
#     test_messages
# )
#
# history = session_manager.load_messages(
#     "day11_test_001"
# )
#
# current_list = context_manager.trim_messages(
#     history,
#     history_budget
# )
#
# print("裁剪前消息数量：", len(history))
# print("裁剪后消息数量：", len(current_list))
#
# total_tokens = sum(
#     context_manager.count_tokens(
#         message.get("content") or ""
#     )
#     for message in current_list
# )
#
# print("实际 Token 数量：", total_tokens)
#
# assert total_tokens <= history_budget
# assert len(current_list) == len(history)
#
#
# last_two = history[-2:]
#
# test_budget = sum(
#     context_manager.count_tokens(
#         item.get("content") or ""
#     )
#     for item in last_two
# )
#
# trimmed = context_manager.trim_messages(
#     history,
#     test_budget
# )
#
# print("测试预算：", test_budget)
# print("裁剪结果：", trimmed)
#
# assert trimmed == last_two
#
# print("真正的裁剪测试通过！")
#
