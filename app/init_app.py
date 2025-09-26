"""
Author: ssgll guo.orm.o@gmail.com
Date: 2025-09-17 17:21:13
LastEditors: ssgll guo.orm.o@gmail.com
LastEditTime: 2025-09-17 18:11:01
FilePath: /fast-curd-01/app/init_app.py
Description:

初始化 FastAPI 应用并配置 Tortoise ORM

Copyright (c) 2025 by ssgll guo.orm.o@gmail.com, All Rights Reserved.
"""

from fastapi import FastAPI, HTTPException
from .settings import config

from tortoise import Tortoise
from contextlib import asynccontextmanager

from .routers import api_router

# from guard.middleware import SecurityMiddleware
# from guard.models import SecurityConfig

# guard_config = SecurityConfig(
#     blocked_countries=["RU", "KP"],  # 封锁来自俄罗斯、朝鲜的IP
#     rate_limit=100,  # 每分钟最多100个请求
#     blocked_user_agents=["curl", "wget"],  # 屏蔽 curl 和 wget的访问
# )


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        await Tortoise.init(config=config.TORTOISE_ORM)
        await Tortoise.generate_schemas()

        app.include_router(api_router)

        # app.add_middleware(SecurityMiddleware, config=guard_config)

        yield
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"数据库初始化错误: {str(e)}")
    finally:
        await Tortoise.close_connections()
