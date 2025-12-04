from sqlalchemy import ForeignKey, func, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from datetime import datetime
from db.database import Base

import enum

class User(Base):
    __tablename__ = 'users'

    id : Mapped[int] = mapped_column(primary_key=True)
    username : Mapped[str]
    email : Mapped[str] = mapped_column(unique=True)
    tel_number : Mapped[int | None] = mapped_column(unique=True, nullable=True)
    created_at: Mapped[datetime] = mapped_column(server_default=text("TIMEZONE('utc', now())"))
    updated_at: Mapped[datetime | None] = mapped_column(server_default=text("TIMEZONE('utc', now())"),onupdate=func.now())

class Status(enum.Enum):
    pending = 'pending'
    confirmed = 'confirmed'
    baking = 'baking'
    delivered = 'delivered'
    cancelled = 'cancelled'

class Order(Base):
    __tablename__ = 'orders'

    id : Mapped[int] = mapped_column(primary_key=True)
    client_id : Mapped[int] = mapped_column(ForeignKey('users.id'))
    total_price : Mapped[float] = mapped_column(default=0)
    status : Mapped[Status] = mapped_column(default=Status.pending)
    created_at: Mapped[datetime] = mapped_column(server_default=text("TIMEZONE('utc', now())"))

    items: Mapped[list["OrderItem"]] = relationship(
        "OrderItem", back_populates="order", cascade="all, delete-orphan")

class Cake(Base):
    __tablename__ = 'cakes'

    id : Mapped[int] = mapped_column(primary_key=True)
    name : Mapped[str]
    weight : Mapped[float]
    description : Mapped[str | None]
    price : Mapped[float] = mapped_column(default=0)
    created_at: Mapped[datetime] = mapped_column(server_default=text("TIMEZONE('utc', now())"))

class OrderItem(Base):
    __tablename__ = 'order_items'

    id : Mapped[int] = mapped_column(primary_key=True)
    order_id : Mapped[int] = mapped_column(ForeignKey('orders.id'))
    cake_id : Mapped[int] = mapped_column(ForeignKey('cakes.id'))
    quantity : Mapped[int] = mapped_column(default=0)
    price_per_unit : Mapped[float] = mapped_column(default=0)

    order: Mapped["Order"] = relationship("Order", back_populates="items")
