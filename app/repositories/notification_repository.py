"""Notification persistence."""
from app.db.database import db
from app.models.entities import Notification


class NotificationRepository:
    def add(self, notification: Notification) -> None:
        db.notifications.append(notification)
