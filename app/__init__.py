"""
Author: ssgll guo.orm.o@gmail.com
Date: 2025-09-17 17:38:21
LastEditors: ssgll guo.orm.o@gmail.com
LastEditTime: 2025-09-17 17:38:34
FilePath: /fast-curd-01/app/__init__.py
Description:

Copyright (c) 2025 by ${git_name_email}, All Rights Reserved.
"""

from .init_app import lifespan
from fastapi import FastAPI

app = FastAPI(lifespan=lifespan)
