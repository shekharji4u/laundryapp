from pydantic import BaseModel
from typing import List, Optional
from enum import Enum
from datetime import datetime

class OrderStatus(str, Enum):
    PENDING = "pending"
    PICKED_UP = "picked_up"
    WASHING = "washing"
    IRONING = "ironing"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"

class ClothMode(str, Enum):
    KG = "kg"
    PIECE = "piece"

class OrderItemBase(BaseModel):
    item_name: str
    quantity: float
    price_per_unit: float

class OrderItemCreate(OrderItemBase):
    pass

class OrderItem(OrderItemBase):
    id: int
    order_id: int

    class Config:
        from_attributes = True

class OrderBase(BaseModel):
    pickup_address: Optional[str] = None
    mode: ClothMode

class OrderCreate(OrderBase):
    items: List[OrderItemCreate]

class OrderUpdate(OrderBase):
    status: Optional[OrderStatus] = None

class Order(OrderBase):
    id: int
    user_id: int
    status: OrderStatus
    total_amount: float
    created_at: datetime
    updated_at: Optional[datetime] = None
    items: List[OrderItem] = []

    class Config:
        from_attributes = True
