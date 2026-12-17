"""Beneficiary management."""
import uuid

from app.common.errors import ConflictError, NotFoundError
from app.models.entities import Beneficiary
from app.models.schemas import BeneficiaryRequest
from app.repositories.beneficiary_repository import BeneficiaryRepository
from app.security.auth import require_owner
from app.services.audit_service import AuditService


class BeneficiaryService:
    def __init__(self, repository: BeneficiaryRepository | None = None):
        self.repository = repository or BeneficiaryRepository()
        self.audit = AuditService()

    def add(self, customer_id: str, request: BeneficiaryRequest) -> Beneficiary:
        existing = self.repository.list_for_customer(customer_id)
        if any(b.account_number == request.account_number for b in existing):
            raise ConflictError("Beneficiary already exists")
        beneficiary = Beneficiary(f"b-{uuid.uuid4().hex[:8]}", customer_id, request.name,
                                  request.account_number, request.ifsc)
        self.repository.save(beneficiary)
        self.audit.record(customer_id, "BENEFICIARY_ADDED", beneficiary.id)
        return beneficiary

    def get_owned(self, beneficiary_id: str, customer_id: str) -> Beneficiary:
        beneficiary = self.repository.get(beneficiary_id)
        if not beneficiary:
            raise NotFoundError("Beneficiary not found")
        require_owner(beneficiary.customer_id, customer_id)
        return beneficiary
