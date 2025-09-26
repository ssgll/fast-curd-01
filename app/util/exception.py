from fastapi.exceptions import (
    HTTPException,
    RequestValidationError,
    ResponseValidationError,
)
from fastapi.requests import Request
from fastapi import status
from fastapi.responses import JSONResponse

from tortoise.exceptions import DoesNotExist, IntegrityError


# 处理对象未找到的异常
async def DoesNotExistHandle(req: Request, exc: DoesNotExist) -> JSONResponse:
    content = dict(
        code=status.HTTP_404_NOT_FOUND,
        msg=f"Object hash not found, exc: {exc},query_params: {req.query_params}",
    )
    return JSONResponse(content=content, status_code=status.HTTP_404_NOT_FOUND)


# 处理数据完整性错误
async def IntegrityErrorHandle(req: Request, exc: IntegrityError) -> JSONResponse:
    content = dict(
        code=status.HTTP_500_INTERNAL_SERVER_ERROR, msg=f"IntegrityError, {exc}"
    )
    return JSONResponse(content, status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)


# 处理 HTTP 异常
async def HttpExcHandle(_: Request, exc: HTTPException) -> JSONResponse:
    content = dict(code=exc.status_code, msg=exc.detail, data=None)
    return JSONResponse(content=content, status_code=exc.status_code)


# 处理请求验证错误
async def RequestValidationHandle(
    _: Request, exc: RequestValidationError
) -> JSONResponse:
    content = dict(code=422, msg=f"RequestValidationError, {exc}")
    return JSONResponse(content=content, status_code=422)


# 处理响应验证错误
async def ResponseValidationHandle(
    _: Request, exc: ResponseValidationError
) -> JSONResponse:
    content = dict(code=500, msg=f"ResponseValidationError, {exc}")
    return JSONResponse(content=content, status_code=500)
