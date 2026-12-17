"""Client for the external bank settlement gateway."""
from decimal import Decimal

import httpx

from app.common.errors import UpstreamError
from app.config.settings import settings


class BankGatewayClient:
    def transfer(self, account_number: str, ifsc: str, amount: Decimal) -> str:
        """Send money through the gateway and return its reference."""
        try:
            response = httpx.post(f"{settings.bank_gateway_url}/api/v1/settlements",
                                  json={"account": account_number, "ifsc": ifsc, "amount": str(amount)},
                                  timeout=None)
            response.raise_for_status()
        except httpx.HTTPError as exc:
            raise UpstreamError("Settlement gateway call failed") from exc
        return response.json()["reference"]
