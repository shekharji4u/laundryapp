from typing import Any, List
from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.api.deps import get_db, get_current_user
from app.schemas.order import OrderCreate
from app.services.order_service import order_service
from app.models.user import User

class OrderController:
    def __init__(
        self,
        db: Session = Depends(get_db),
        current_user: User = Depends(get_current_user),
    ):
        self.db = db
        self.current_user = current_user

    def read_orders(self, skip: int = 0, limit: int = 100) -> Any:
        """
        Retrieve orders logic.
        """
        if self.current_user.is_superuser:
            orders = order_service.get_user_orders(self.db, user_id=self.current_user.id)
        else:
            orders = order_service.get_user_orders(self.db, user_id=self.current_user.id)
        return orders

    def create_order(self, order_in: OrderCreate) -> Any:
        """
        Create new order logic.
        """
        order = order_service.create_order(db=self.db, order_in=order_in, user_id=self.current_user.id)
        return order

    def read_order(self, order_id: int) -> Any:
        """
        Get order by ID logic.
        """
        order = order_service.get_order(db=self.db, order_id=order_id)
        if not order:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="order_not_found")
        if not self.current_user.is_superuser and (order.user_id != self.current_user.id):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="not_enough_permissions")
        return order
