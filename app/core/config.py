"""
应用配置模块
从环境变量读取配置，使用pydantic进行验证
"""
import json
import os
from typing import List, Optional, Any
from pydantic import field_validator, model_validator, ConfigDict
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # 基础配置
    model_config = ConfigDict(
        env_file=".env",
        case_sensitive=True,
        # 允许从环境变量读取，即使没有在类中定义
        extra="ignore"
    )


settings = Settings()

# 调试：输出 ChromaDB 配置（仅在开发环境）
import os
if os.getenv("DEBUG", "False").lower() == "true" or settings.DEBUG:
    print(f"[DEBUG] ChromaDB 配置:")
    print(f"  CHROMA_HOST: {settings.CHROMA_HOST} (type: {type(settings.CHROMA_HOST)})")
    print(f"  CHROMA_PORT: {settings.CHROMA_PORT} (type: {type(settings.CHROMA_PORT)})")
    print(f"  CHROMA_DB_PATH: {settings.CHROMA_DB_PATH}")

