"""Payment persistence."""
from app.db.database import db
from app.models.entities import Payment


class PaymentRepository:
    def get(self, payment_id: str) -> Payment | None:
        return db.payments.get(payment_id)

    def save(self, payment: Payment) -> None:
        db.payments[payment.id] = payment

    def list_for_account(self, account_id: str) -> list[Payment]:
        rows = [p for p in db.payments.values() if p.account_id == account_id]
        return sorted(rows, key=lambda p: p.created_at, reverse=True)
