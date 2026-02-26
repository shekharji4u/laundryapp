import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, AsyncMock
from app.main import app
from contextlib import asynccontextmanager

from fastapi_limiter import FastAPILimiter

# Mock Rate Limiter logic completely at the module level
async def mock_identifier(request):
    return "mock_test_ip"

FastAPILimiter.redis = AsyncMock()
FastAPILimiter.identifier = mock_identifier
FastAPILimiter.http_callback = AsyncMock()

# Prevent actual Redis connection running during tests
@asynccontextmanager
async def mock_lifespan(app):
    yield

app.router.lifespan_context = mock_lifespan

# A minimal test for OTP logic
def test_request_otp_not_found(client: TestClient):
    response = client.post(
        "/api/v1/request-otp",
        json={"phone_number": "9999999999"}
    )
    
    assert response.status_code == 404
    assert response.json()["error"] == "User with this phone number not found."

def test_request_otp_success_and_login(client: TestClient, db_session):
    from app.models.user import User
    from app.services.auth_service import user_service
    from app.schemas.user import UserCreate

    db = db_session
    
    # Create test user
    user = user_service.get_by_email(db, email="testuser_otp@example.com")
    if not user:
        user_in = UserCreate(
            email="testuser_otp@example.com", 
            password="securepassword",
            phone_number="1234567890",
            full_name="OTP Test User"
        )
        user = user_service.create(db, obj_in=user_in)
        db.commit()
        db.refresh(user)
        
    print(f"Created Test User. ID: {user.id}, Phone: {user.phone_number}, Email: {user.email}")
    check_user = user_service.get_by_email(db, email="testuser_otp@example.com")
    print("Does User Exist in DB right now?", check_user is not None)

    # 1. Request OTP
    response_otp = client.post(
        "/api/v1/request-otp",
        json={"phone_number": "1234567890"}
    )
    assert response_otp.status_code == 200
    assert "OTP generated successfully" in response_otp.json()["msg"]
    
    otp_code = response_otp.json()["otp"]
    
    # 2. Login with OTP
    response_login = client.post(
        "/api/v1/login/otp",
        json={"phone_number": "1234567890", "otp_code": otp_code}
    )
    
    assert response_login.status_code == 200
    assert "access_token" in response_login.json()
    assert response_login.json()["token_type"] == "bearer"
    
    # Clean up
    db.delete(user)
    db.commit()
    db.close()
