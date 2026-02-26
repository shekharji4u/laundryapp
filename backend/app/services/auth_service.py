from typing import Optional
from sqlalchemy.orm import Session
from app.models.user import User
from app.core import security
from app.services.user_service import user_service
import random
from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)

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

    def generate_otp(self, db: Session, phone_number: str) -> Optional[str]:
        """
        Generates a 6-digit OTP and saves it to the user.
        Mocks sending the SMS to console.
        """
        user = db.query(User).filter(User.phone_number == phone_number).first()
        if not user:
            return None
            
        otp_code = str(random.randint(100000, 999999))
        otp_expire_at = datetime.utcnow() + timedelta(minutes=5)
        
        user.otp_code = otp_code
        user.otp_expire_at = otp_expire_at
        db.add(user)
        db.commit()
        
        # MOCK SENDING SMS
        logger.info(f"MOCK SMS: Your OTP is {otp_code}. It will expire in 5 minutes. (Sent to {phone_number})")
        
        return otp_code

    def verify_otp(self, db: Session, phone_number: str, otp_code: str) -> Optional[User]:
        """
        Validates the OTP code against what is stored for the user, ensuring it's not expired.
        """
        user = db.query(User).filter(User.phone_number == phone_number).first()
        if not user:
            return None
            
        if not user.otp_code or not user.otp_expire_at:
            return None
            
        if user.otp_code != otp_code:
            return None
            
        if datetime.utcnow() > user.otp_expire_at.replace(tzinfo=None):
            return None
            
        # Optional: clear OTP after successful use
        user.otp_code = None
        user.otp_expire_at = None
        db.add(user)
        db.commit()
        
        return user

auth_service = AuthService()
