"""Application errors rendered as RFC 7807 problem details."""
from fastapi import Request
from fastapi.responses import JSONResponse


class AppError(Exception):
    status = 400
    title = "Bad request"

    def __init__(self, detail: str):
        super().__init__(detail)
        self.detail = detail


class NotFoundError(AppError):
    status, title = 404, "Resource not found"


class ForbiddenError(AppError):
    status, title = 403, "Forbidden"


class ConflictError(AppError):
    status, title = 409, "Conflict"


class BusinessRuleError(AppError):
    status, title = 422, "Business rule violated"


class UpstreamError(AppError):
    status, title = 502, "Upstream service unavailable"


async def app_error_handler(request: Request, exc: AppError) -> JSONResponse:
    body = {"type": "about:blank", "title": exc.title, "status": exc.status,
            "detail": exc.detail, "instance": request.url.path}
    return JSONResponse(body, status_code=exc.status, media_type="application/problem+json")
