BENEFICIARY = {"name": "Ravi Kumar", "account_number": "123456789012", "ifsc": "HDFC0001234"}


def _beneficiary(client, auth):
    return client.post("/api/v1/beneficiaries", json=BENEFICIARY, headers=auth).json()["id"]


def test_payment_is_completed_and_idempotent(client, auth):
    body = {"account_id": "a-100", "beneficiary_id": _beneficiary(client, auth), "amount": "1500.00"}
    headers = {**auth, "Idempotency-Key": "key-1"}
    first = client.post("/api/v1/payments", json=body, headers=headers)
    second = client.post("/api/v1/payments", json=body, headers=headers)
    assert first.status_code == 201
    assert first.json()["status"] == "COMPLETED"
    assert second.json()["id"] == first.json()["id"]


def test_insufficient_balance_returns_problem_details(client, auth):
    body = {"account_id": "a-100", "beneficiary_id": _beneficiary(client, auth), "amount": "400000.00"}
    response = client.post("/api/v1/payments", json=body, headers={**auth, "Idempotency-Key": "key-2"})
    assert response.status_code == 422
    assert response.headers["content-type"].startswith("application/problem+json")


def test_requests_without_token_are_rejected(client):
    assert client.get("/api/v1/accounts/a-100").status_code == 401
