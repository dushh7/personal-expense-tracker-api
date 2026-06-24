from fastapi import Request
from fastapi.responses import JSONResponse

from app.utils.logger import logger


async def global_exception_handler(
    request: Request,
    exc: Exception
):
    logger.error(
        f"Unhandled Error | "
        f"{request.method} "
        f"{request.url.path} | "
        f"{str(exc)}"
    )

    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": "Internal Server Error"
        }
    )