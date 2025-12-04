from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from db.database import get_db
from db.templates import OrderCreate, OrderRead, UserCreate

from storage.clients import get_client_with_email, post_client, get_client
from storage.cakes import get_all_cakes
from storage.orders import get_orders, get_order, post_order, get_clients_orders

from config import ADMIN_PSW

router_orders = APIRouter(prefix="/orders", tags=["orders"])

def check_admin(admin):
    if admin != ADMIN_PSW:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")

def check_user(db, user_id):
    user = get_client(db, user_id)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

@router_orders.get("/admin/", response_model=List[OrderRead])
def get_all_orders(admin: str, db: Session = Depends(get_db)):
    check_admin(admin)
    return get_orders(db)

@router_orders.get("/{client_id}", response_model=List[OrderRead])
def get_all_orders_from_client(client_id: int, db: Session = Depends(get_db)):
    check_user(db, client_id)
    return get_clients_orders(db, client_id)

@router_orders.get("/{order_id}", response_model=OrderRead)
def get_order_by_id(order_id: int, db: Session = Depends(get_db)) -> OrderRead:
    order = get_order(db, order_id)
    if order is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found")
    return order

@router_orders.post("/", response_model=OrderRead)
def create_order(order: OrderCreate, db: Session = Depends(get_db)) -> OrderRead:
    client = get_client_with_email(db, order.client_email)
    if client is None:
        new_user = UserCreate(username='user', email=order.client_email, tel_number=None)
        client = post_client(db, new_user)

    cakes = {c.id: c for c in get_all_cakes(db)}
    for item in order.items:
        if item.cake_id not in cakes:
            raise HTTPException(status_code=400, detail=f"Cake with id {item.cake_id} does not exist")
        if item.quantity <= 0:
            raise HTTPException(status_code=400, detail=f"Quantity must be >= 1")

    total_price = 0
    for item in order.items:
        cake = cakes[item.cake_id]
        total_price += item.quantity * cake.price
    return post_order(db, order, client.id, round(total_price, 2))



