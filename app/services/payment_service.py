"""Payment processing: validate, debit, settle and notify."""
import uuid

from app.clients.bank_gateway_client import BankGatewayClient
from app.common.errors import BusinessRuleError, NotFoundError, UpstreamError
from app.common.logging import get_logger
from app.config.settings import settings
from app.models.entities import Payment, PaymentStatus
from app.models.schemas import PaymentRequest
from app.repositories.payment_repository import PaymentRepository
from app.services.account_service import AccountService
from app.services.audit_service import AuditService
from app.services.beneficiary_service import BeneficiaryService
from app.services.customer_service import CustomerService
from app.services.notification_service import NotificationService
from app.utils.idempotency import idempotency_store

logger = get_logger(__name__)


class PaymentService:
    def __init__(self, gateway: BankGatewayClient | None = None):
        self.gateway = gateway or BankGatewayClient()
        self.payments = PaymentRepository()
        self.accounts = AccountService()
        self.beneficiaries = BeneficiaryService()
        self.customers = CustomerService()
        self.notifications = NotificationService()
        self.audit = AuditService()

    def create(self, customer_id: str, request: PaymentRequest, idempotency_key: str) -> Payment:
        key = f"{customer_id}:{idempotency_key}"
        previous = idempotency_store.lookup(key)
        if previous:
            return self.payments.get(previous)
        if request.amount > settings.max_payment_amount:
            raise BusinessRuleError("Amount exceeds the per-transaction limit")
        account = self.accounts.get_owned(request.account_id, customer_id)
        beneficiary = self.beneficiaries.get_owned(request.beneficiary_id, customer_id)
        self.accounts.debit(account, request.amount)
        payment = Payment(f"p-{uuid.uuid4().hex[:8]}", account.id, beneficiary.id, request.amount)
        try:
            payment.gateway_reference = self.gateway.transfer(
                beneficiary.account_number, beneficiary.ifsc, request.amount)
            payment.status = PaymentStatus.COMPLETED
        except UpstreamError:
            self.accounts.credit(account, request.amount)
            payment.status = PaymentStatus.FAILED
            logger.warning(f"Settlement failed for payment {payment.id}")
        self.payments.save(payment)
        idempotency_store.remember(key, payment.id)
        self.audit.record(customer_id, f"PAYMENT_{payment.status.value}", payment.id)
        self.notifications.payment_status(self.customers.get(customer_id), payment)
        return payment

    def get_owned(self, payment_id: str, customer_id: str) -> Payment:
        payment = self.payments.get(payment_id)
        if not payment:
            raise NotFoundError("Payment not found")
        self.accounts.get_owned(payment.account_id, customer_id)
        return payment

    def history(self, account_id: str, customer_id: str) -> list[Payment]:
        self.accounts.get_owned(account_id, customer_id)
        return self.payments.list_for_account(account_id)
