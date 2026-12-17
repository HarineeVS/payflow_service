"""Beneficiary persistence."""
from app.db.database import db
from app.models.entities import Beneficiary


class BeneficiaryRepository:
    def get(self, beneficiary_id: str) -> Beneficiary | None:
        return db.beneficiaries.get(beneficiary_id)

    def save(self, beneficiary: Beneficiary) -> None:
        db.beneficiaries[beneficiary.id] = beneficiary

    def list_for_customer(self, customer_id: str) -> list[Beneficiary]:
        return [b for b in db.beneficiaries.values() if b.customer_id == customer_id]
