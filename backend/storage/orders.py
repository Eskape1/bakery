from sqlalchemy.orm import Session

from db.models import Order, OrderItem
from db.templates import OrderCreate

from storage.cakes import get_cake


def get_orders(db: Session):
    return db.query(Order).all()

def get_clients_orders(db: Session, client_id: int):
    return db.query(Order).filter(Order.client_id == client_id).all()


def get_order(db: Session, order_id: int):
    return db.query(Order).filter(Order.id == order_id).first()


def post_order(db: Session, order: OrderCreate, client_id: int, total_price: float):
    new_order = Order(client_id=client_id, total_price=total_price)
    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    for item in order.items:
        cake = get_cake(db, item.cake_id)

        db.add(OrderItem(
            order_id=new_order.id,
            cake_id=item.cake_id,
            quantity=item.quantity,
            price_per_unit=cake.price))

    db.commit()
    db.refresh(new_order)

    return new_order

