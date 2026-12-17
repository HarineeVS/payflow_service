"""In-memory database with demo seed data. Replace with PostgreSQL in production."""
from decimal import Decimal

from app.models.entities import Account, Customer


class Database:
    def __init__(self):
        self.reset()

    def reset(self) -> None:
        self.customers = {"c-100": Customer("c-100", "Asha Rao", "9800000001", "asha@example.com")}
        self.accounts = {"a-100": Account("a-100", "c-100", "50100012345678", Decimal("250000.00"))}
        self.beneficiaries: dict = {}
        self.payments: dict = {}
        self.notifications: list = []
        self.audit_events: list = []


db = Database()
