from sqlalchemy.orm import Session
from app.services.user_service import user_service
from app.schemas.user import UserCreate
from app.models.user import User
from app.core import security
from fastapi import HTTPException
from app.core import security

class AuthService:
    def authenticate(self, db: Session, email: str, password: str) -> User:
        user = user_service.get_by_email(db, email=email)
        if not user:
            return None
        if not security.verify_password(password, user.hashed_password):
            return None
        return user

auth_service = AuthService()
