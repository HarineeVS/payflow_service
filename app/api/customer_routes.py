"""Customer profile endpoints."""
from fastapi import APIRouter, Depends

from app.security.auth import current_customer
from app.services.customer_service import CustomerService

router = APIRouter(prefix="/api/v1/customers", tags=["customers"])
service = CustomerService()


@router.get("/me")
def get_profile(customer_id: str = Depends(current_customer)) -> dict:
    customer = service.get(customer_id)
    return {"id": customer.id, "name": customer.name, "mobile": customer.mobile,
            "email": customer.email, "preferred_channel": customer.preferred_channel.value}
