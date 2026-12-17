"""Domain entities."""
from dataclasses import dataclass, field
from datetime import datetime, timezone
from decimal import Decimal
from enum import Enum


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


class PaymentStatus(str, Enum):
    PENDING = "PENDING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"


class Channel(str, Enum):
    SMS = "SMS"
    EMAIL = "EMAIL"


@dataclass
class Customer:
    id: str
    name: str
    mobile: str
    email: str
    preferred_channel: Channel = Channel.SMS


@dataclass
class Account:
    id: str
    customer_id: str
    number: str
    balance: Decimal
    currency: str = "INR"
    active: bool = True


@dataclass
class Beneficiary:
    id: str
    customer_id: str
    name: str
    account_number: str
    ifsc: str
    created_at: datetime = field(default_factory=utcnow)


@dataclass
class Payment:
    id: str
    account_id: str
    beneficiary_id: str
    amount: Decimal
    status: PaymentStatus = PaymentStatus.PENDING
    gateway_reference: str = ""
    created_at: datetime = field(default_factory=utcnow)


@dataclass
class AuditEvent:
    actor: str
    action: str
    resource_id: str
    at: datetime = field(default_factory=utcnow)


@dataclass
class Notification:
    customer_id: str
    channel: Channel
    message: str
    status: str
