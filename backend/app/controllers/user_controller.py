from typing import Any
from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.api import deps
from app.models.user import User
from app.schemas.user import UserCreate
from app.services.user_service import user_service

class UserController:
    def __init__(
        self,
        db: Session = Depends(deps.get_db),
        current_user: User = Depends(deps.get_current_active_superuser),
    ):
        self.db = db
        self.current_user = current_user

    def read_users(self, skip: int = 0, limit: int = 100) -> Any:
        """
        Retrieve users logic.
        """
        return user_service.get_multi(self.db, skip=skip, limit=limit)

    def create_user(self, user_in: UserCreate) -> Any:
        """
        Create new user logic.
        """
        user = user_service.get_by_email(self.db, email=user_in.email)
        if user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="username_exists",
            )
        return user_service.create(self.db, obj_in=user_in)

class MeController:
    def __init__(
        self,
        db: Session = Depends(deps.get_db),
        current_user: User = Depends(deps.get_current_active_user),
    ):
        self.db = db
        self.current_user = current_user

    def read_me(self) -> Any:
        """
        Get current active user.
        """
        return self.current_user
