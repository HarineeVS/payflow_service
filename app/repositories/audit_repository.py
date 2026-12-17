"""Append-only audit trail."""
from app.db.database import db
from app.models.entities import AuditEvent


class AuditRepository:
    def append(self, event: AuditEvent) -> None:
        db.audit_events.append(event)
