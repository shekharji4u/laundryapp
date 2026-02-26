from typing import Optional
from sqlalchemy.orm import Session
from app.models.user import User
from app.core import security
from app.services.user_service import user_service

class AuthService:
    def authenticate(self, db: Session, email: str, password: str) -> Optional[User]:
        """
        Authenticate a user by email and password.
        """
        user = user_service.get_by_email(db, email=email)
        if not user:
            return None
        if not security.verify_password(password, user.hashed_password):
            return None
        return user

    def user_is_active(self, user: User) -> bool:
        """
        Check if user is active.
        """
        return user.is_active

    def recover_password(self, db: Session, email: str) -> Optional[str]:
        """
        Generate password reset token. In a real app, this sends an email.
        For now, we return the token directly (for development).
        """
        user = user_service.get_by_email(db, email=email)
        if not user:
            return None
        password_reset_token = security.generate_password_reset_token(email)
        # TODO: send_reset_password_email(email_to=user.email, email=email, token=password_reset_token)
        return password_reset_token

    def reset_password(self, db: Session, token: str, new_password: str) -> bool:
        """
        Reset password using token.
        """
        email = security.verify_password_reset_token(token)
        if not email:
            return False
        user = user_service.get_by_email(db, email=email)
        if not user:
            return False
        
        # Update user password using UserService update mechanism or direct
        hashed_password = security.get_password_hash(new_password)
        user.hashed_password = hashed_password
        db.add(user)
        db.commit()
        return True

auth_service = AuthService()
