"""Account lookups and balance movements."""
from decimal import Decimal

from app.common.errors import BusinessRuleError, NotFoundError
from app.models.entities import Account
from app.repositories.account_repository import AccountRepository
from app.security.auth import require_owner


class AccountService:
    def __init__(self, repository: AccountRepository | None = None):
        self.repository = repository or AccountRepository()

    def get_owned(self, account_id: str, customer_id: str) -> Account:
        account = self.repository.get(account_id)
        if not account:
            raise NotFoundError("Account not found")
        require_owner(account.customer_id, customer_id)
        return account

    def debit(self, account: Account, amount: Decimal) -> None:
        if not account.active:
            raise BusinessRuleError("Account is not active")
        if account.balance < amount:
            raise BusinessRuleError("Insufficient balance")
        self.repository.adjust_balance(account.id, -amount)

    def credit(self, account: Account, amount: Decimal) -> None:
        self.repository.adjust_balance(account.id, amount)
