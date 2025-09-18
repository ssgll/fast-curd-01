"""
Author: ssgll guo.orm.o@gmail.com
Date: 2025-09-17 19:40:02
LastEditors: ssgll guo.orm.o@gmail.com
LastEditTime: 2025-09-18 14:24:09
FilePath: /fast-curd-01/app/routers/user.py
Description:

Copyright (c) 2025 by ${git_name_email}, All Rights Reserved.
"""

from fastapi import APIRouter, HTTPException, status
from ..model import UserOut, UserInDB, UserCreate, UserUpdate
from typing import List
from ..util import encrypt
from tortoise.exceptions import DoesNotExist

router = APIRouter()


# 获取用户列表
@router.get("/", response_model=List[UserOut])
async def get_users():
    try:
        users = await UserInDB.all()
        return users
    except HTTPException:
        #! 重新抛出已经抛出的 HTTPException，确保它不会被下面的 Exception 捕获
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取用户列表失败:{str(e)}")


# 获取单个用户
@router.get("/{user_id}", response_model=UserOut)
async def get_user(user_id: str):
    try:
        userInDB = await UserInDB.filter(is_active=True).get_or_none(id=user_id)
        if not userInDB:
            raise HTTPException(status_code=404, detail="用户不存在或已被禁用")
        return UserOut.model_validate(userInDB)
    except HTTPException:
        #! 重新抛出已经抛出的 HTTPException，确保它不会被下面的 Exception 捕获
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取用户失败:{str(e)}")


@router.post("/", response_model=UserOut)
async def create_user(user_create: UserCreate):
    try:
        hashed_password = encrypt.get_password_hash(user_create.password)

        user = await UserInDB.create(
            name=user_create.name,
            email=user_create.email,
            password_hash=hashed_password,
        )
        await user.save()
    except HTTPException:
        #! 重新抛出已经抛出的 HTTPException，确保它不会被下面的 Exception 捕获
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="用户创建失败"
        )
    return UserOut.model_validate(user)


@router.put("/", response_model=UserOut)
async def update_user(user_update: UserUpdate):
    try:
        user = await UserInDB.get_or_none(id=user_update.id)
        if not user:
            raise HTTPException(status_code=404, detail="用户不存在")
        if user_update.name:
            user.name = user_update.name
        if user_update.password:
            user.password_hash = encrypt.get_password_hash(user_update.password)
        if user_update.email:
            user.email = user_update.email
        if user_update.is_active is not None:
            user.is_active = user_update.is_active

        await user.save()

        return UserOut.model_validate(user)

    except HTTPException:
        #! 重新抛出已经抛出的 HTTPException，确保它不会被下面的 Exception 捕获
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{user_id}", response_model=UserOut)
async def delete_user(user_id: str):
    try:
        user = await UserInDB.get_or_none(id=user_id)
        if not user:
            raise HTTPException(status_code=404, detail="用户不存在或被禁用")

        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN, detail="用户已被禁用或删除"
            )

        # 在删除之前验证用户并记录用户的信息
        user_out = UserOut.model_validate(user)

        user.is_active = False
        await user.save()

        # 返回验证后的用户信息
        return user_out
    except DoesNotExist:
        raise HTTPException(status_code=404, detail="用户不存在")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"删除用户过程中发生服务器内部错误: {str(e)}",
        )
