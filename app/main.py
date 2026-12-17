"""PayFlow service entrypoint."""
from fastapi import FastAPI, Request

from app.api import account_routes, beneficiary_routes, customer_routes, payment_routes
from app.common.errors import AppError, app_error_handler
from app.common.logging import new_correlation_id
from app.config.settings import settings

app = FastAPI(title=settings.app_name, version="1.0.0")
app.add_exception_handler(AppError, app_error_handler)
for module in (payment_routes, account_routes, beneficiary_routes, customer_routes):
    app.include_router(module.router)


@app.middleware("http")
async def add_correlation_id(request: Request, call_next):
    value = new_correlation_id(request.headers.get("X-Correlation-ID"))
    response = await call_next(request)
    response.headers["X-Correlation-ID"] = value
    return response


@app.get("/health")
def health() -> dict:
    return {"status": "UP"}
