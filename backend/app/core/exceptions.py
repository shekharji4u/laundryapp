from fastapi import Request, HTTPException, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from app.core.i18n import get_translation, get_locale

async def http_exception_handler(request: Request, exc: HTTPException):
    """
    Handle standard HTTP exceptions with localized messages.
    """
    lang = await get_locale(request)
    message = get_translation(exc.detail, lang) if isinstance(exc.detail, str) else exc.detail
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": message, "code": exc.status_code},
    )

async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """
    Handle request validation errors with localized messages.
    """
    lang = await get_locale(request)
    errors = []
    for error in exc.errors():
        msg = get_translation("validation_error", lang)
        errors.append({"loc": error["loc"], "msg": f"{msg}: {error['msg']}", "type": error["type"]})
    
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={"detail": errors, "message": get_translation("validation_error", lang)},
    )

async def generic_exception_handler(request: Request, exc: Exception):
    """
    Handle unexpected server errors.
    """
    lang = await get_locale(request)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"error": get_translation("internal_server_error", lang), "code": status.HTTP_500_INTERNAL_SERVER_ERROR},
    )
