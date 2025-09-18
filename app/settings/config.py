"""
Author: ssgll guo.orm.o@gmail.com
Date: 2025-09-17 16:43:15
LastEditors: ssgll guo.orm.o@gmail.com
LastEditTime: 2025-09-17 18:13:35
FilePath: /fast-curd-01/app/settings/config.py
Description:

Copyright (c) 2025 by ${git_name_email}, All Rights Reserved.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict
import os


class Config(BaseSettings):
    VERSION: str
    NAME: str
    ADMIN_EMAIL: str
    DATABASE_TYPE: str
    DATABASE_NAME: str
    DATABASE_HOST: str
    DATABASE_PORT: int
    DATABASE_USERNAME: str
    DATABASE_PASSWORD: str
    DATABASE_DRIVER: str
    SECRET_KEY: str
    DEBUG: bool

    @property
    def PROJECT_ROOT(self) -> str:
        return os.path.join(os.path.dirname(__file__), os.path.pardir, os.path.pardir)

    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="APP_",
        extra="allow",
        case_sensitive=False,
    )

    @property
    def TORTOISE_ORM(self) -> dict:
        return {
            "connections": {
                "default": f"{self.DATABASE_TYPE}://{self.DATABASE_USERNAME}:{self.DATABASE_PASSWORD}@{self.DATABASE_HOST}:{self.DATABASE_PORT}/{self.DATABASE_NAME}"
            },
            "apps": {
                "models": {
                    "models": ["app.model.user"],
                    "default_connection": "default",
                }
            },
            "use_tz": False,
            "generate_schemas": True,
            "echo": self.DEBUG,  # 使用 DEBUG 变量来控制 SQL 输出
        }


config = Config()  # type:ignore
