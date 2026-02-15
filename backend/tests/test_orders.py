from unittest.mock import patch
from fastapi import status
from fastapi.testclient import TestClient
from app.main import app
from app.api.deps import get_db, get_current_user
from app.models.user import User

client = TestClient(app)

def mock_get_current_user():
    return User(id=1, email="test@example.com", is_active=True, is_superuser=False, orders=[])

app.dependency_overrides[get_current_user] = mock_get_current_user

def test_read_orders_empty():
    """
    Test reading orders when no orders exist.
    """
    with patch("app.controllers.order_controller.order_service") as mock_service:
        mock_service.get_user_orders.return_value = []
        response = client.get("/api/v1/orders/")
        assert response.status_code == status.HTTP_200_OK
        assert response.json() == []

def test_create_order():
    """
    Test creating an order.
    """
    with patch("app.controllers.order_controller.order_service") as mock_service:
        mock_service.create_order.return_value = {
            "id": 1,
            "user_id": 1,
            "status": "pending",
            "pickup_address": "Testing Lane",
            "items": [],
            "mode": "piece",
            "total_amount": 0.0,
            "created_at": "2023-01-01T00:00:00"
        }
        
        payload = {
            "pickup_address": "Testing Lane",
            "mode": "piece",
            "items": [
                {"item_name": "Shirt", "quantity": 2, "price_per_unit": 50.0}
            ]
        }
        response = client.post("/api/v1/orders/", json=payload)
        assert response.status_code == status.HTTP_200_OK
        data = response.json()
        assert data["id"] == 1
        assert data["pickup_address"] == "Testing Lane"
