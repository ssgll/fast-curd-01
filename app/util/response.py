"""
Author: ssgll guo.orm.o@gmail.com
Date: 2025-09-21 11:52:56
LastEditors: ssgll guo.orm.o@gmail.com
LastEditTime: 2025-09-22 11:03:55
FilePath: /fast-curd-01/app/util/response.py
Description:

Copyright (c) 2025 by ${git_email}, All Rights Reserved.
"""

"""
Author: ssgll guo.orm.o@gmail.com
Date: 2025-09-21 11:52:56
LastEditors: ssgll guo.orm.o@gmail.com
LastEditTime: 2025-09-21 11:53:03
FilePath: /fast-curd-01/app/util/response.py
Description:

Copyright (c) 2025 by ${git_email}, All Rights Reserved.
"""
from pydantic import BaseModel
from typing import Optional, Any, Generic, TypeVar
from fastapi import status

T = TypeVar("T")


class Response(BaseModel, Generic[T]):
    code: int
    message: str
    data: Optional[T] = None

    @classmethod
    def success(
        cls, data: Any = None, message: str = "success", code: int = status.HTTP_200_OK
    ):
        return cls(code=code, message=message, data=data)

    @classmethod
    def error(
        cls,
        message: str = "failure",
        code: int = status.HTTP_500_INTERNAL_SERVER_ERROR,
    ):
        return cls(code=code, message=message)
