# 案件管理系统

同一套案件业务函数支持命令行和自然语言查询。命令行可创建、查询、修改状态和统计已结案案件。Agent 当前向模型提供查询和创建两个工具。

## 独立安装和测试

以下命令在 projects/case_management 目录运行，使用已激活的 Python 3.10+ 虚拟环境。已从仓库根目录安装依赖时可跳过安装。

~~~powershell
python -m pip install -e ".[test]"
python -m pytest -q
python -m case_management.cli
~~~

命令行首次启动时若没有 data/cases.json，会从空列表开始。输入 0 保存并退出。需要演示数据时，可以在文件尚不存在的情况下从 [样例](data/cases.example.json) 初始化。

~~~powershell
if (-not (Test-Path -LiteralPath data/cases.json)) {
    Copy-Item -LiteralPath data/cases.example.json -Destination data/cases.json
}
~~~

开发模式通过源码位置定位 data/cases.json，切换工作目录不会改变数据位置。普通安装使用用户目录下的 .case_management/cases.json。

## 运行 Agent

设置 DEEPSEEK_API_KEY 环境变量，或在本项目目录或仓库根目录的 .env 中填写。可选项为 DEEPSEEK_BASE_URL 和 DEEPSEEK_MODEL。运行以下命令会向配置的模型服务发起请求。

~~~powershell
python -m case_management.agent
~~~

默认演示问题为“帮我查询案件1001”。Agent 使用内存里的示例案件，退出后不保留更改。调用 run_agent 时，可以传入自己的案件列表和客户端。工具返回的结果会发给模型，请使用适合发送的样例数据。

## 如何读代码

| 模块 | 重点 |
| --- | --- |
| [cli.py](src/case_management/cli.py) | 接收输入，启动时加载案件，退出时保存 |
| [case.py](src/case_management/case.py) | 直接操作传入的案件列表 |
| [storage.py](src/case_management/storage.py) | 读写 JSON 文件 |
| [tools.py](src/case_management/tools.py) | 将函数和描述注册在一起，生成模型工具列表和参数校验规则 |
| [dispatcher.py](src/case_management/dispatcher.py) | 按名称查找函数，校验参数，返回统一的成功或失败结果 |
| [agent.py](src/case_management/agent.py) | 组织模型请求，按工具调用 ID 回传结果 |
| [config.py](src/case_management/config.py) | 选择数据路径，配置模型和客户端 |

第一轮模型可以直接回答，也可以请求多个工具。每次调用都获得一条带对应 ID 的结果。第二轮模型根据这些结果回答问题。当前实现支持一轮工具调用。

## 如何验证改动

修改工具参数时，先运行调度和工具测试，再运行全部测试。测试中的模型响应来自本地模拟，命令行测试使用临时目录。

~~~powershell
python -m pytest -q tests/test_tools.py tests/test_dispatcher.py
python -m pytest -q
~~~
