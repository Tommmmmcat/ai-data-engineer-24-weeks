# AI 数据工程师 24 周学习代码库

配合 [Notion 每日学习打卡](https://app.notion.com/p/3bf5fdbf016f8078ba51f8beb30e54d8) 记录每日练习、技术笔记和可独立运行的项目。

## 从哪里开始

| 想做的事 | 入口 |
| --- | --- |
| 回看 Python 基础、文件读写、类型注解和模块导入 | [第 1 周](learning/week01/) |
| 逐步理解两次模型请求和工具调用 | [Day 10 分步示例](learning/week02/day10_agent.py) |
| 比较加入参数校验前后的代码 | [工具调度笔记](notes/week02/agent_dispatch.md) |
| 运行案件管理命令行或完整 Agent | [案件管理项目](projects/case_management/README.md) |

按实际学习日归档，每七天一周。Notion 第 2 周计划为 Python 数据处理，本仓库第 2 周目前记录 HTTP、LLM 和 Agent 练习。Day 8 保留原有空文件。

## 安装与验证

以下 PowerShell 命令从仓库根目录运行。使用 Python 3.10 及以上版本，本次验证使用 Python 3.12。已有 venv 时跳过第一行。

~~~powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m pytest -q
~~~

依赖清单以可编辑模式安装案件管理包。PyCharm 选择同一个 venv 解释器后，练习和测试都可以直接导入 case_management，无需手动修改模块搜索路径。

## 运行示例

~~~powershell
# 本地练习与命令行，无需密钥
.\venv\Scripts\python.exe learning/week01/import_example.py
.\venv\Scripts\python.exe -m case_management.cli

# 以下两个入口会调用模型，运行前先配置密钥
.\venv\Scripts\python.exe learning/week02/day10_agent.py
.\venv\Scripts\python.exe -m case_management.agent
~~~

如果根目录还没有 .env，复制 [.env.example](.env.example) 为 .env 并在本地填写 DEEPSEEK_API_KEY。已有 .env 时保留原文件。环境变量优先于文件配置。测试使用模拟响应，不调用模型服务。

## 添加新练习

1. 在 learning/weekNN/ 下按 dayNN_topic.py 命名，配套测试放在该周的 tests/。
2. 将技术笔记写入 notes/weekNN/，将可以复用的逻辑放入 projects/ 下对应项目。练习可以导入项目，独立项目无需导入练习。
3. 练习样例放在 data/samples/，原始数据和清洗结果分别放在 data/raw/ 和 data/processed/。Day 4 写入 outputs/day04/，保留原样例文件。
4. 项目测试与项目放在一起，根目录 tests/ 留给跨项目测试。新增项目后更新本页入口。

## 提交前检查

~~~powershell
git status --short
git diff --stat
git diff --cached --stat
~~~

只选择要提交的源码、文档和公开样例。密钥、本地案件及运行产物应保持忽略。提交信息可沿用 learn、feat、fix、docs、refactor、test 前缀。
