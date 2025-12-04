from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from pydantic import EmailStr
from db.database import get_db
from db.templates import UserRead, UserCreate, UserUpdate
from storage.clients import get_client, get_client_with_email, get_client_with_phone_number, post_client, update_client#,delete_client


router_clients = APIRouter(prefix="/clients", tags=["clients"])


def check_user(db, user_id):
    user = get_client(db, user_id)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")




@router_clients.get("/id/{client_id}", response_model=UserRead)
def get_client_by_id(user_id: int, db: Session = Depends(get_db)) ->UserRead:
    check_user(db, user_id)
    return get_client(db, user_id)

@router_clients.get("/email/{client_email}", response_model=UserRead)
def get_client_by_email(email: EmailStr, db: Session = Depends(get_db)) -> UserRead:
    user = get_client_with_email(db, email)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return get_client_with_email(db, email)


@router_clients.post("/", response_model=UserCreate)
def post_new_client(user: UserCreate, db: Session = Depends(get_db)) -> UserRead:
    check = get_client_with_email(db, user.email)
    if check is not None:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")
    if user.tel_number is not None:
        check = get_client_with_phone_number(db, user.tel_number)
        if check is not None:
            raise HTTPException(status_code=400, detail="Phone number already registered")
    return post_client(db, user)


@router_clients.patch("/{client_id}", response_model=UserUpdate)
def update_client_by_id(user_id: int, user: UserUpdate, db: Session = Depends(get_db)) -> UserRead:
    check_user(db, user_id)
    if user.email is not None:
        check = get_client_with_email(db, user.email)
        if check is not None and check.id != user_id:
            raise HTTPException(status_code=400, detail="Email already registered")

    if user.tel_number is not None:
        check = get_client_with_phone_number(db, user.tel_number)
        if check is not None and check.id != user_id:
            raise HTTPException(status_code=400, detail="Phone number already registered")

    return update_client(db, user_id, user)


