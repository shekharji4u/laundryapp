from sqlalchemy.orm import Session
from app.models.order import Order, OrderItem, ClothMode
from app.schemas.order import OrderCreate, OrderUpdate
from app.models.user import User

class OrderService:
    def get_user_orders(self, db: Session, user_id: int):
        return db.query(Order).filter(Order.user_id == user_id).all()

    def get_order(self, db: Session, order_id: int):
        return db.query(Order).filter(Order.id == order_id).first()

    def create_order(self, db: Session, order_in: OrderCreate, user_id: int):
        # Calculate total price based on mode
        # Dummy calculation logic for now
        total_items = 0
        total_price = 0.0

        for item in order_in.items:
            # item.quantity and item.price_per_unit needs to be validated or fetched from a global pricelist
            # For simplicity, we trust the input price or assume a fixed price
            total_price += item.quantity * item.price_per_unit 
            
            # If using discount coupons, apply here.

        db_order = Order(
            user_id=user_id,
            pickup_address=order_in.pickup_address,
            mode=order_in.mode,
            total_amount=total_price
            # Status defaults to PENDING
        )
        db.add(db_order)
        db.commit()
        db.refresh(db_order)

        for item in order_in.items:
            db_item = OrderItem(
                order_id=db_order.id,
                item_name=item.item_name,
                quantity=item.quantity,
                price_per_unit=item.price_per_unit
            )
            db.add(db_item)
        
        db.commit()
        db.refresh(db_order)
        return db_order

    def update_status(self, db: Session, order_id: int, status: str):
        order = self.get_order(db, order_id)
        if order:
            order.status = status
            db.commit()
            db.refresh(order)
        return order

order_service = OrderService()
