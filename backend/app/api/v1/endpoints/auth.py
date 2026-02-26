from typing import Any
from fastapi import APIRouter, Depends, Body
from fastapi.security import OAuth2PasswordRequestForm
from app.controllers.auth_controller import AuthController
from app.schemas.token import Token
from app.schemas.user import OTPRequest, OTPLogin
from fastapi_limiter.depends import RateLimiter

router = APIRouter()

@router.post("/login/access-token", response_model=Token, dependencies=[Depends(RateLimiter(times=5, minutes=1))])
def login_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    controller: AuthController = Depends()
) -> Any:
    """
    OAuth2 compatible token login, get an access token for future requests.
    """
    return controller.login_access_token(form_data=form_data)

@router.post("/password-recovery/{email}", response_model=Any, dependencies=[Depends(RateLimiter(times=3, minutes=10))])
def recover_password(
    email: str,
    controller: AuthController = Depends()
) -> Any:
    """
    Password Recovery.
    """
    return controller.recover_password(email=email)

@router.post("/reset-password", response_model=Any, dependencies=[Depends(RateLimiter(times=5, minutes=10))])
def reset_password(
    token: str = Body(..., embed=True),
    new_password: str = Body(..., embed=True),
    controller: AuthController = Depends()
) -> Any:
    """
    Reset password.
    """
    return controller.reset_password(token=token, new_password=new_password)

@router.post("/request-otp", response_model=Any, dependencies=[Depends(RateLimiter(times=3, minutes=10))])
def request_otp(
    otp_request: OTPRequest = Body(...),
    controller: AuthController = Depends()
) -> Any:
    """
    Request a new 6-digit OTP code sent to the provided phone number.
    """
    return controller.request_otp(otp_request=otp_request)

@router.post("/login/otp", response_model=Token, dependencies=[Depends(RateLimiter(times=5, minutes=1))])
def login_otp(
    otp_login: OTPLogin = Body(...),
    controller: AuthController = Depends()
) -> Any:
    """
    Login using a phone number and OTP code.
    """
    return controller.login_with_otp(otp_login=otp_login)
