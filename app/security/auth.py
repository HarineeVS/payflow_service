"""Signed bearer tokens and ownership checks."""
import hashlib
import hmac
import time

from fastapi import Header, HTTPException

from app.common.errors import ForbiddenError
from app.config.settings import settings


def _sign(payload: str) -> str:
    return hmac.new(settings.token_secret.encode(), payload.encode(), hashlib.sha256).hexdigest()


def issue_token(customer_id: str, ttl: int | None = None) -> str:
    expires = int(time.time()) + (ttl or settings.token_ttl_seconds)
    payload = f"{customer_id}.{expires}"
    return f"{payload}.{_sign(payload)}"


def current_customer(authorization: str = Header(default="")) -> str:
    """Return the authenticated customer id or reject the request."""
    token = authorization.removeprefix("Bearer ").strip()
    try:
        customer_id, expires, signature = token.split(".")
        valid = hmac.compare_digest(signature, _sign(f"{customer_id}.{expires}"))
        if not valid or int(expires) < time.time():
            raise ValueError("invalid token")
    except ValueError as exc:
        raise HTTPException(401, "Invalid or expired token") from exc
    return customer_id


def require_owner(resource_customer_id: str, customer_id: str) -> None:
    if resource_customer_id != customer_id:
        raise ForbiddenError("You do not have access to this resource")
