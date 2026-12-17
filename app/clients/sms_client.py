"""Client for the SMS provider."""
import httpx

from app.config.settings import settings


class SmsClient:
    def send(self, mobile: str, message: str) -> bool:
        try:
            response = httpx.post(f"{settings.sms_provider_url}/api/v1/messages",
                                  json={"to": mobile, "text": message},
                                  timeout=settings.http_timeout_seconds)
            return response.is_success
        except httpx.HTTPError:
            return False
