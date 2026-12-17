"""Sends payment status messages to customers."""
from app.clients.sms_client import SmsClient
from app.common.logging import get_logger
from app.models.entities import Channel, Customer, Notification, Payment
from app.repositories.notification_repository import NotificationRepository

logger = get_logger(__name__)


class NotificationService:
    def __init__(self, sms: SmsClient | None = None, repository: NotificationRepository | None = None):
        self.sms = sms or SmsClient()
        self.repository = repository or NotificationRepository()

    def payment_status(self, customer: Customer, payment: Payment) -> Notification:
        message = f"Payment {payment.id} of INR {payment.amount} is {payment.status.value}."
        delivered = False
        if customer.preferred_channel == Channel.SMS:
            logger.info(f"Sending SMS to {customer.mobile}")
            delivered = self.sms.send(customer.mobile, message)
        notification = Notification(customer.id, customer.preferred_channel, message,
                                    "SENT" if delivered else "FAILED")
        self.repository.add(notification)
        return notification
