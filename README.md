# payflow-service

Retail payments service: accounts, beneficiaries, payments, transaction history and customer notifications.

## Layout
`app/api` routes, `app/services` business rules, `app/repositories` persistence,
`app/clients` outbound integrations, `app/security` authentication, `tests` pytest suite.

## Run
    pip install -r requirements.txt
    uvicorn app.main:app --reload --port 8100
    pytest

Data is held in memory and resets on restart.
