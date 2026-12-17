"""Beneficiary endpoints."""
from fastapi import APIRouter, Depends

from app.models.schemas import BeneficiaryRequest
from app.security.auth import current_customer
from app.services.beneficiary_service import BeneficiaryService
from app.utils.masking import mask_account

router = APIRouter(prefix="/api/v1/beneficiaries", tags=["beneficiaries"])
service = BeneficiaryService()


@router.post("", status_code=201)
def add_beneficiary(body: BeneficiaryRequest, customer_id: str = Depends(current_customer)) -> dict:
    beneficiary = service.add(customer_id, body)
    return {"id": beneficiary.id, "name": beneficiary.name,
            "account_number": mask_account(beneficiary.account_number)}
