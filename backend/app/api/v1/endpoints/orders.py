from typing import Any, List
from fastapi import APIRouter, Depends
from app.schemas.order import Order as OrderSchema
from app.schemas.order import OrderCreate
from app.controllers.order_controller import OrderController

router = APIRouter()

@router.get("/", response_model=List[OrderSchema])
def read_orders(
    skip: int = 0,
    limit: int = 100,
    controller: OrderController = Depends(),
) -> Any:
    """
    Retrieve orders.
    """
    return controller.read_orders(skip=skip, limit=limit)

@router.post("/", response_model=OrderSchema)
def create_order(
    order_in: OrderCreate,
    controller: OrderController = Depends(),
) -> Any:
    """
    Create new order.
    """
    return controller.create_order(order_in=order_in)

@router.get("/{order_id}", response_model=OrderSchema)
def read_order(
    order_id: int,
    controller: OrderController = Depends(),
) -> Any:
    """
    Get order by ID.
    """
    return controller.read_order(order_id=order_id)
