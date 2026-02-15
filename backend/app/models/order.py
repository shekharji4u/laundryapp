from sqlalchemy import Column, Integer, String, ForeignKey, Float, DateTime, Enum, func
from sqlalchemy.orm import relationship
import enum
from app.core.database import Base

class OrderStatus(str, enum.Enum):
    PENDING = "pending"
    PICKED_UP = "picked_up"
    WASHING = "washing"
    IRONING = "ironing"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"

class ClothMode(str, enum.Enum):
    KG = "kg"
    PIECE = "piece"

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    status = Column(Enum(OrderStatus), default=OrderStatus.PENDING)
    mode = Column(Enum(ClothMode), default=ClothMode.PIECE)
    total_amount = Column(Float, default=0.0)
    pickup_address = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    owner = relationship("User", back_populates="orders")
    items = relationship("OrderItem", back_populates="order")

class OrderItem(Base):
    __tablename__ = "order_items"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"))
    item_name = Column(String) # e.g., Shirt, Pant, or "Mixed Load"
    quantity = Column(Float) # Can be count or weight
    price_per_unit = Column(Float)
    
    order = relationship("Order", back_populates="items")
