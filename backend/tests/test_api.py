
import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database import Base, get_db
from app import models


# Create a separate temporary database for testing
@pytest.fixture
def client():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool
    )

    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=engine
    )

    Base.metadata.create_all(bind=engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.pop(get_db, None)
    Base.metadata.drop_all(bind=engine)
    engine.dispose()


# Helper function to create a customer
def create_customer(client, national_id, phone_number):
    response = client.post(
        "/customers/",
        json={
            "full_name": "Test Customer",
            "national_id": national_id,
            "phone_number": phone_number
        }
    )

    assert response.status_code == 201
    return response.json()["id"]


# Helper function to create a recipient
def create_recipient(client, customer_id, national_id, phone_number):
    response = client.post(
        "/recipients/",
        json={
            "customer_id": customer_id,
            "full_name": "Test Recipient",
            "national_id": national_id,
            "phone_number": phone_number
        }
    )

    assert response.status_code == 201
    return response.json()["id"]


# CUSTOMER API TESTS

def test_create_customer(client):
    response = client.post(
        "/customers/",
        json={
            "full_name": "Tendai Moyo",
            "national_id": "TEST-CUST-001",
            "phone_number": "+263771111111"
        }
    )

    assert response.status_code == 201
    assert response.json()["full_name"] == "Tendai Moyo"


def test_reject_duplicate_customer_national_id(client):
    create_customer(client, "TEST-CUST-002", "+263771111112")

    response = client.post(
        "/customers/",
        json={
            "full_name": "Another Customer",
            "national_id": "TEST-CUST-002",
            "phone_number": "+263771111113"
        }
    )

    assert response.status_code == 409


def test_reject_duplicate_customer_phone(client):
    create_customer(client, "TEST-CUST-003", "+263771111114")

    response = client.post(
        "/customers/",
        json={
            "full_name": "Another Customer",
            "national_id": "TEST-CUST-004",
            "phone_number": "+263771111114"
        }
    )

    assert response.status_code == 409


# RECIPIENT API TESTS

def test_create_recipient(client):
    customer_id = create_customer(
        client, "TEST-CUST-005", "+263771111115"
    )

    response = client.post(
        "/recipients/",
        json={
            "customer_id": customer_id,
            "full_name": "Sarah Dube",
            "national_id": "TEST-REC-001",
            "phone_number": "+263772222221"
        }
    )

    assert response.status_code == 201
    assert response.json()["full_name"] == "Sarah Dube"


def test_reject_duplicate_recipient_for_same_customer(client):
    customer_id = create_customer(
        client, "TEST-CUST-006", "+263771111116"
    )

    create_recipient(
        client, customer_id, "TEST-REC-002", "+263772222222"
    )

    response = client.post(
        "/recipients/",
        json={
            "customer_id": customer_id,
            "full_name": "Another Recipient",
            "national_id": "TEST-REC-002",
            "phone_number": "+263772222223"
        }
    )

    assert response.status_code == 409


def test_same_recipient_can_belong_to_different_customers(client):
    first_customer = create_customer(
        client, "TEST-CUST-007", "+263771111117"
    )

    second_customer = create_customer(
        client, "TEST-CUST-008", "+263771111118"
    )

    create_recipient(
        client, first_customer, "TEST-REC-003", "+263772222224"
    )

    response = client.post(
        "/recipients/",
        json={
            "customer_id": second_customer,
            "full_name": "Same Recipient",
            "national_id": "TEST-REC-003",
            "phone_number": "+263772222224"
        }
    )

    assert response.status_code == 201


def test_reject_recipient_for_nonexistent_customer(client):
    response = client.post(
        "/recipients/",
        json={
            "customer_id": 999,
            "full_name": "Test Recipient",
            "national_id": "TEST-REC-004",
            "phone_number": "+263772222225"
        }
    )

    assert response.status_code == 404


# TRANSFER API TESTS

def test_create_transfer(client):
    customer_id = create_customer(
        client, "TEST-CUST-009", "+263771111119"
    )

    recipient_id = create_recipient(
        client, customer_id, "TEST-REC-005", "+263772222226"
    )

    response = client.post(
        "/transfers/",
        json={
            "customer_id": customer_id,
            "recipient_id": recipient_id,
            "amount": 100
        }
    )

    assert response.status_code == 201
    assert response.json()["fee"] == "3.00"
    assert response.json()["total"] == "103.00"
    assert response.json()["status"] == "PENDING"


def test_reject_transfer_below_minimum_amount(client):
    customer_id = create_customer(
        client, "TEST-CUST-010", "+263771111120"
    )

    recipient_id = create_recipient(
        client, customer_id, "TEST-REC-006", "+263772222227"
    )

    response = client.post(
        "/transfers/",
        json={
            "customer_id": customer_id,
            "recipient_id": recipient_id,
            "amount": 5
        }
    )

    assert response.status_code == 400


def test_reject_transfer_above_maximum_amount(client):
    customer_id = create_customer(
        client, "TEST-CUST-011", "+263771111121"
    )

    recipient_id = create_recipient(
        client, customer_id, "TEST-REC-007", "+263772222228"
    )

    response = client.post(
        "/transfers/",
        json={
            "customer_id": customer_id,
            "recipient_id": recipient_id,
            "amount": 1500
        }
    )

    assert response.status_code == 400


def test_reject_transfer_to_another_customers_recipient(client):
    first_customer = create_customer(
        client, "TEST-CUST-012", "+263771111122"
    )

    second_customer = create_customer(
        client, "TEST-CUST-013", "+263771111123"
    )

    recipient_id = create_recipient(
        client, second_customer, "TEST-REC-008", "+263772222229"
    )

    response = client.post(
        "/transfers/",
        json={
            "customer_id": first_customer,
            "recipient_id": recipient_id,
            "amount": 100
        }
    )

    assert response.status_code == 404
