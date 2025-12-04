from sqlalchemy.orm import Session
from pydantic import EmailStr

from db.models import User
from db.templates import UserCreate, UserUpdate


def get_client(db: Session, user_id: int):
    user = db.query(User).filter(User.id == user_id).first()
    return user

def get_client_with_email(db: Session, email: EmailStr):
    return db.query(User).filter(User.email == email).first()

def get_client_with_phone_number(db: Session, tel_number: int):
    return db.query(User).filter(User.tel_number == tel_number).first()

def post_client(db: Session, user: UserCreate):
    user_new = User(**user.model_dump())
    db.add(user_new)
    db.commit()
    db.refresh(user_new)
    return user_new


def update_client(db: Session, user_id: int, user: UserUpdate):
    user_new = get_client(db, user_id)
    if user.username is not None:
        user_new.username = user.username
    if user.email is not None:
        user_new.email = str(user.email)
    if user.tel_number is not None:
        user_new.tel_number = user.tel_number
    db.commit()
    db.refresh(user_new)
    return user_new



'''def delete_client(db: Session, user_id: int):
    user = db.query(User).filter(User.id == user_id).first()
    db.delete(user)
    db.commit()
    db.refresh(User)
    return {"message": "Client deleted"}'''


