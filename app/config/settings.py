"""Runtime settings read from environment variables."""
import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    app_name: str = "payflow-service"
    token_secret: str = os.getenv("PAYFLOW_TOKEN_SECRET", "local-development-only")
    token_ttl_seconds: int = int(os.getenv("PAYFLOW_TOKEN_TTL", "900"))
    bank_gateway_url: str = os.getenv("BANK_GATEWAY_URL", "https://gateway.example.internal")
    sms_provider_url: str = os.getenv("SMS_PROVIDER_URL", "https://sms.example.internal")
    http_timeout_seconds: float = float(os.getenv("HTTP_TIMEOUT", "5"))
    max_payment_amount: int = int(os.getenv("MAX_PAYMENT_AMOUNT", "500000"))


settings = Settings()
