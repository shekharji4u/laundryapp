from typing import Any, List
from fastapi import APIRouter, Depends
from app.schemas.user import User as UserSchema
from app.schemas.user import UserCreate
from app.controllers.user_controller import UserController, MeController

router = APIRouter()

@router.get("/", response_model=List[UserSchema])
def read_users(
    skip: int = 0,
    limit: int = 100,
    controller: UserController = Depends(),
) -> Any:
    """
    Retrieve users.
    """
    return controller.read_users(skip=skip, limit=limit)

@router.post("/", response_model=UserSchema)
def create_user(
    user_in: UserCreate,
    controller: UserController = Depends(),
) -> Any:
    """
    Create new user.
    """
    return controller.create_user(user_in=user_in)

@router.get("/me", response_model=UserSchema)
def read_user_me(
    controller: MeController = Depends(),
) -> Any:
    """
    Get current user.
    """
    return controller.read_me()
