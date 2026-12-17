"""Customer profile operations."""
from app.common.errors import NotFoundError
from app.models.entities import Customer
from app.repositories.customer_repository import CustomerRepository


class CustomerService:
    def __init__(self, repository: CustomerRepository | None = None):
        self.repository = repository or CustomerRepository()

    def get(self, customer_id: str) -> Customer:
        customer = self.repository.get(customer_id)
        if not customer:
            raise NotFoundError("Customer not found")
        return customer
