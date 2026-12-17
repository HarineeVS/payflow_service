"""Records security relevant actions."""
from app.models.entities import AuditEvent
from app.repositories.audit_repository import AuditRepository


class AuditService:
    def __init__(self, repository: AuditRepository | None = None):
        self.repository = repository or AuditRepository()

    def record(self, actor: str, action: str, resource_id: str) -> None:
        self.repository.append(AuditEvent(actor=actor, action=action, resource_id=resource_id))
