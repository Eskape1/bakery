from sqlalchemy.orm import Session

from db.models import Cake
from db.templates import CakeCreate, CakeUpdate


def get_cake(db: Session, cake_id: int):
    return db.query(Cake).filter(Cake.id == cake_id).first()

def get_all_cakes(db: Session):
    return db.query(Cake).all()

def post_cake(db: Session, cake: CakeCreate):
    cake_new = Cake(**cake.model_dump())
    db.add(cake_new)
    db.commit()
    db.refresh(cake_new)
    return cake_new

def patch_cake(db: Session, cake_id: int, cake: CakeUpdate):
    cake_new = get_cake(db, cake_id)
    if cake.name is not None:
        cake_new.username = cake.name
    if cake.weight is not None:
        cake_new.weight = cake.weight
    if cake.description is not None:
        cake_new.description = cake.description
    if cake.price is not None:
        cake_new.price = cake.price
    db.commit()
    db.refresh(cake_new)
    return cake_new

def delete_cake(db: Session, cake_id: int):
    cake = get_cake(db, cake_id)
    db.delete(cake)
    db.commit()
    return cake

