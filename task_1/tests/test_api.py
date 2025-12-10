import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database import SessionLocal, engine
from app.models import Base
from app.redis_cache import clear_cache

client = TestClient(app)

@pytest.fixture(autouse=True)
def setup_database():
    Base.metadata.create_all(bind=engine)
    clear_cache()
    yield
    Base.metadata.drop_all(bind=engine)
    clear_cache()

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()

def test_create_address():
    response = client.post(
        "/address",
        json={"phone": "+79161234567", "address": "Test Address"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["phone"] == "+79161234567"
    assert data["address"] == "Test Address"

def test_create_duplicate_address():
    client.post("/address", json={"phone": "+79161234568", "address": "Test"})
    response = client.post("/address", json={"phone": "+79161234568", "address": "Test2"})
    assert response.status_code == 409

def test_get_address():
    client.post("/address", json={"phone": "+79161234569", "address": "Test Get"})
    response = client.get("/address/+79161234569")
    assert response.status_code == 200
    assert response.json()["address"] == "Test Get"

def test_get_nonexistent_address():
    response = client.get("/address/+79160000000")
    assert response.status_code == 404

def test_update_address():
    client.post("/address", json={"phone": "+79161234570", "address": "Old Address"})
    response = client.put(
        "/address/+79161234570",
        json={"address": "New Address"}
    )
    assert response.status_code == 200
    assert response.json()["address"] == "New Address"

def test_update_nonexistent_address():
    response = client.put(
        "/address/+79160000001",
        json={"address": "New Address"}
    )
    assert response.status_code == 404

def test_delete_address():
    client.post("/address", json={"phone": "+79161234571", "address": "To Delete"})
    response = client.delete("/address/+79161234571")
    assert response.status_code == 204

def test_delete_nonexistent_address():
    response = client.delete("/address/+79160000002")
    assert response.status_code == 404

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"