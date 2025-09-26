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
from uuid import UUID

from ..util import Response

router = APIRouter()


# 获取用户列表
@router.get("/", response_model=Response[List[UserOut]])
async def get_users():
    try:
        users = await UserInDB.all()
        return Response(code=status.HTTP_200_OK, data=users, message="Users found")
    except HTTPException:
        #! 重新抛出已经抛出的 HTTPException，确保它不会被下面的 Exception 捕获
        raise
    except Exception as e:
        return Response(
            code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            message=f"System error:{e}",
        )


# 获取单个用户
@router.get("/{user_id}", response_model=Response[UserOut])
async def get_user(user_id: str):
    try:
        userInDB = await UserInDB.filter(is_active=True).get_or_none(id=user_id)
        if not userInDB:
            return Response(
                code=status.HTTP_404_NOT_FOUND,
                message="The user does not exist or has been disabled",
            )
        return Response(
            code=status.HTTP_200_OK,
            data=UserOut.model_validate(userInDB),
            message="User found",
        )
    except HTTPException:
        #! 重新抛出已经抛出的 HTTPException，确保它不会被下面的 Exception 捕获
        raise
    except Exception as e:
        return Response(
            code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            message=f"System error: {e}",
        )


@router.post("/", response_model=Response[UserOut])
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
        return Response(
            code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            message="Create user failure",
        )
    return Response(
        code=status.HTTP_200_OK,
        data=UserOut.model_validate(user),
        message="User creation successful",
    )


@router.put("/{user_id}", response_model=Response[UserOut])
async def update_user(user_id: UUID, user_update: UserUpdate):
    try:
        user = await UserInDB.get_or_none(id=user_id)
        if not user:
            raise HTTPException(status_code=404, detail="The user does not exist")
        if user_update.name:
            user.name = user_update.name
        if user_update.password:
            user.password_hash = encrypt.get_password_hash(user_update.password)
        if user_update.email:
            user.email = user_update.email
        if user_update.is_active is not None:
            user.is_active = user_update.is_active

        await user.save()

        return Response(
            code=status.HTTP_200_OK,
            data=user,
            message="Modification complete",
        )

    except HTTPException as e:
        #! 重新抛出已经抛出的 HTTPException，确保它不会被下面的 Exception 捕获
        raise
    except Exception as e:
        return Response(
            code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            message=f"System error:{e}",
        )


@router.delete("/{user_id}", response_model=Response[UserOut])
async def delete_user(user_id: str):
    try:
        user = await UserInDB.get_or_none(id=user_id)
        if not user:
            raise HTTPException(
                status_code=404, detail="The user does not exist or has been deleted"
            )

        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="The user does not exist or has been disabled",
            )

        # 在删除之前验证用户并记录用户的信息
        user_out = UserOut.model_validate(user)

        user.is_active = False
        await user.save()

        # 返回验证后的用户信息
        return Response(
            code=status.HTTP_200_OK,
            data=UserOut.model_validate(user_out),
            message="Deletion completed",
        )
    except DoesNotExist:
        return Response(
            code=status.HTTP_404_NOT_FOUND,
            message="User does not exist",
        )
    except HTTPException:
        raise
    except Exception as e:
        return Response(
            code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            message="System error",
        )
