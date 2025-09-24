"""
配置管理模块
用于管理项目中的各种配置参数
"""

import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

class Config:
    """配置类"""
    
    # API密钥配置
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
    
    # 模型配置
    DEFAULT_MODEL = "gpt-3.5-turbo"
    DEFAULT_EMBEDDING_MODEL = "text-embedding-ada-002"
    
    # 数据路径配置
    DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
    MODELS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "models")
    CONFIG_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "config")
    
    # 确保目录存在
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(MODELS_DIR, exist_ok=True)
    os.makedirs(CONFIG_DIR, exist_ok=True)