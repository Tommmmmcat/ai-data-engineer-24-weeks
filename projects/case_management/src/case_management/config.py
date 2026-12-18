"""集中配置路径和模型连接，导入模块时不加载密钥。"""

import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

# 开发模式使用项目数据目录。普通安装时避免向 site-packages 写数据。
PROJECT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = (
    PROJECT_DIR / "data"
    if (PROJECT_DIR / "pyproject.toml").is_file()
    else Path.home() / ".case_management"
)
CASES_FILE = DATA_DIR / "cases.json"


def get_model() -> str:
    return os.getenv("DEEPSEEK_MODEL", "deepseek-flash")


def create_client() -> OpenAI:
    """仅在启动模型功能时加载 .env，已设置的环境变量优先。"""
    load_dotenv()
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        raise RuntimeError("请在环境变量或 .env 中设置 DEEPSEEK_API_KEY")
    return OpenAI(
        api_key=api_key,
        base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com"),
        timeout=30,
    )
