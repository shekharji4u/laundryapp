from datetime import timedelta
from typing import Any
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.core import security
from app.core.config import settings
from app.services.auth_service import auth_service
from app.schemas.token import Token
from app.schemas.user import User as UserSchema, OTPRequest, OTPLogin

class AuthController:
    def __init__(self, db: Session = Depends(get_db)):
        self.db = db

    def login_access_token(self, form_data: OAuth2PasswordRequestForm) -> Any:
        """
        OAuth2 compatible token login, get an access token for future requests.
        """
        user = auth_service.authenticate(
            db=self.db, email=form_data.username, password=form_data.password
        )
        if not user:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Incorrect email or password")
        elif not auth_service.user_is_active(user):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Inactive user")
        
        access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        return {
            "access_token": security.create_access_token(
                user.id, expires_delta=access_token_expires
            ),
            "token_type": "bearer",
        }

    def recover_password(self, email: str) -> Any:
        """
        Password Recovery.
        """
        token = auth_service.recover_password(db=self.db, email=email)
        if not token:
             raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="The user with this username does not exist in the system.",
            )
        # In production this would just return a success message after sending email
        return {"msg": "Password recovery email sent", "token": token}

    def reset_password(self, token: str, new_password: str) -> Any:
        """
        Reset password.
        """
        success = auth_service.reset_password(db=self.db, token=token, new_password=new_password)
        if not success:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid token or user not found",
            )
        return {"msg": "Password updated successfully"}

    def request_otp(self, otp_request: OTPRequest) -> Any:
        otp_code = auth_service.generate_otp(db=self.db, phone_number=otp_request.phone_number)
        if not otp_code:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User with this phone number not found."
            )
        return {"msg": "OTP generated successfully. In production, this would be sent via SMS.", "otp": otp_code}

    def login_with_otp(self, otp_login: OTPLogin) -> Any:
        user = auth_service.verify_otp(db=self.db, phone_number=otp_login.phone_number, otp_code=otp_login.otp_code)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid or expired OTP"
            )
        if not auth_service.user_is_active(user):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Inactive user"
            )

        access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        return {
            "access_token": security.create_access_token(
                user.id, expires_delta=access_token_expires
            ),
            "token_type": "bearer",
        }
