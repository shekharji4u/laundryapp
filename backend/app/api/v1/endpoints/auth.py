from typing import Any
from fastapi import APIRouter, Depends, Body
from fastapi.security import OAuth2PasswordRequestForm
from app.controllers.auth_controller import AuthController
from app.schemas.token import Token

router = APIRouter()

@router.post("/login/access-token", response_model=Token)
def login_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    controller: AuthController = Depends()
) -> Any:
    """
    OAuth2 compatible token login, get an access token for future requests.
    """
    return controller.login_access_token(form_data=form_data)

@router.post("/password-recovery/{email}", response_model=Any)
def recover_password(
    email: str,
    controller: AuthController = Depends()
) -> Any:
    """
    Password Recovery.
    """
    return controller.recover_password(email=email)

@router.post("/reset-password", response_model=Any)
def reset_password(
    token: str = Body(..., embed=True),
    new_password: str = Body(..., embed=True),
    controller: AuthController = Depends()
) -> Any:
    """
    Reset password.
    """
    return controller.reset_password(token=token, new_password=new_password)
