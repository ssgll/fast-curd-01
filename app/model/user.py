"""
Author: ssgll guo.orm.o@gmail.com
Date: 2025-09-17 15:49:18
LastEditors: ssgll guo.orm.o@gmail.com
LastEditTime: 2025-09-18 15:35:07
FilePath: /fast-curd-01/app/model/user.py
Description:

Copyright (c) 2025 by ${git_name_email}, All Rights Reserved.
"""

from pydantic import BaseModel, Field, EmailStr, ConfigDict
from typing import Optional, Union
from uuid import UUID, uuid4
from datetime import datetime
from tortoise.models import Model
from tortoise import fields


# 基础模型
class UserBase(BaseModel):
    name: str
    email: str
    # is_active: bool = Field(default=True)


# 创建模型
class UserCreate(UserBase):
    password: str = Field(
        ...,
        min_length=8,
        description="密码至少包含8个字符",
        examples=["strongPassword123"],
    )


# 响应模型
class UserOut(UserBase):
    id: UUID = Field(..., examples=["6a322238-2134-47ea-8a2c"])
    is_active: bool
    create_at: datetime
    model_config = ConfigDict(from_attributes=True)


# 数据库模型
class UserInDB(Model):
    id = fields.UUIDField(pk=True, default=uuid4)
    name = fields.CharField(max_length=254)
    email = fields.CharField(max_length=254)
    password_hash = fields.CharField(256)
    create_at = fields.DatetimeField(default=datetime.now)
    updated_at = fields.DatetimeField(auto_now=True)
    is_active = fields.BooleanField(default=True)

    class Meta:  # type:ignore
        table = "users"


# 更新模型
class UserUpdate(UserBase):
    id: UUID
    password: Optional[str] = None
    email: Optional[EmailStr] = None  # type: ignore
    name: Optional[str] = None  # type: ignore
    is_active: Optional[bool] = None
