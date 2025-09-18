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


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        await Tortoise.init(config=config.TORTOISE_ORM)
        await Tortoise.generate_schemas()

        app.include_router(api_router)

        yield
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"数据库初始化错误: {str(e)}")
    finally:
        await Tortoise.close_connections()
