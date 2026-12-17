"""Request and response schemas."""
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid")


class PaymentRequest(Strict):
    account_id: str
    beneficiary_id: str
    amount: Decimal = Field(gt=0, max_digits=12, decimal_places=2)


class PaymentResponse(BaseModel):
    id: str
    account_id: str
    amount: Decimal
    status: str


class BeneficiaryRequest(Strict):
    name: str = Field(min_length=2, max_length=80)
    account_number: str = Field(pattern=r"^\d{9,18}$")
    ifsc: str = Field(pattern=r"^[A-Z]{4}0[A-Z0-9]{6}$")
