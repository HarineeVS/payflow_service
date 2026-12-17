"""Account endpoints."""
from fastapi import APIRouter, Depends

from app.security.auth import current_customer
from app.services.account_service import AccountService
from app.services.payment_service import PaymentService
from app.utils.masking import mask_account

router = APIRouter(prefix="/api/v1/accounts", tags=["accounts"])
accounts = AccountService()
payments = PaymentService()


@router.get("/{account_id}")
def get_account(account_id: str, customer_id: str = Depends(current_customer)) -> dict:
    account = accounts.get_owned(account_id, customer_id)
    return {"id": account.id, "number": mask_account(account.number),
            "balance": str(account.balance), "currency": account.currency}


@router.get("/{account_id}/transactions")
def list_transactions(account_id: str, customer_id: str = Depends(current_customer)) -> list[dict]:
    return [{"id": p.id, "amount": str(p.amount), "status": p.status.value,
             "created_at": p.created_at.isoformat()}
            for p in payments.history(account_id, customer_id)]
