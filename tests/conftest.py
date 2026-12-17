import pytest
from fastapi.testclient import TestClient

from app.api import payment_routes
from app.db.database import db
from app.main import app
from app.security.auth import issue_token


class FakeGateway:
    def transfer(self, account_number, ifsc, amount):
        return "gw-ref-1"


@pytest.fixture
def client(monkeypatch):
    db.reset()
    service = payment_routes.service
    monkeypatch.setattr(service, "gateway", FakeGateway())
    monkeypatch.setattr(service.notifications.sms, "send", lambda mobile, message: True)
    return TestClient(app)


@pytest.fixture
def auth():
    return {"Authorization": f"Bearer {issue_token('c-100')}"}
