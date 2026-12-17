"""Payment endpoints."""
from fastapi import APIRouter, Depends, Header

from app.models.entities import Payment
from app.models.schemas import PaymentRequest, PaymentResponse
from app.security.auth import current_customer
from app.services.payment_service import PaymentService

router = APIRouter(prefix="/api/v1/payments", tags=["payments"])
service = PaymentService()


def to_response(payment: Payment) -> PaymentResponse:
    return PaymentResponse(id=payment.id, account_id=payment.account_id,
                           amount=payment.amount, status=payment.status.value)


@router.post("", status_code=201)
def create_payment(body: PaymentRequest, idempotency_key: str = Header(),
                   customer_id: str = Depends(current_customer)) -> PaymentResponse:
    return to_response(service.create(customer_id, body, idempotency_key))


@router.get("/{payment_id}")
def get_payment(payment_id: str, customer_id: str = Depends(current_customer)) -> PaymentResponse:
    return to_response(service.get_owned(payment_id, customer_id))
