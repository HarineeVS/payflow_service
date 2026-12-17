"""Customer persistence."""
from app.db.database import db
from app.models.entities import Customer


class CustomerRepository:
    def get(self, customer_id: str) -> Customer | None:
        return db.customers.get(customer_id)

    def save(self, customer: Customer) -> None:
        db.customers[customer.id] = customer
