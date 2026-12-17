"""Account persistence."""
from decimal import Decimal

from app.db.database import db
from app.models.entities import Account


class AccountRepository:
    def get(self, account_id: str) -> Account | None:
        return db.accounts.get(account_id)

    def adjust_balance(self, account_id: str, delta: Decimal) -> None:
        db.accounts[account_id].balance += delta
