from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session
from db.database import get_db
from db.templates import CakeRead, CakeCreate, CakeUpdate
from storage.cakes import get_cake, get_all_cakes, post_cake, patch_cake, delete_cake

from config import ADMIN_PSW




router_cakes = APIRouter(prefix="/cakes", tags=["cakes"])

def check_cake(cake_id: int, db: Session = Depends(get_db)):
    cake = get_cake(db, cake_id)
    if cake is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Cake not found")

def check_admin(admin):
    if admin != ADMIN_PSW:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Access denied")


@router_cakes.get("/")
def get_cakes(cake_id: int | None = None, db: Session = Depends(get_db)):
    if cake_id is not None:
        check_cake(cake_id, db)
        return get_cake(db, cake_id)
    return get_all_cakes(db)

@router_cakes.get("/{cake_id}", response_model=CakeRead)
def get_cake_by_id(cake_id: int, db: Session = Depends(get_db)) -> CakeRead:
    check_cake(cake_id, db)
    return get_cake(db, cake_id)

@router_cakes.post("/admin/",response_model=CakeCreate)
def add_new_cake(admin: str, cake: CakeCreate, db: Session = Depends(get_db)) -> CakeRead:
    check_admin(admin)
    return post_cake(db, cake)

@router_cakes.patch("/admin/{cake_id}", response_model=CakeUpdate)
def update_cake_by_id(admin: str, cake_id: int, cake: CakeUpdate, db: Session = Depends(get_db)) -> CakeRead:

    check_admin(admin)
    check_cake(cake_id, db)
    return patch_cake(db, cake_id, cake)

@router_cakes.delete("/admin/{cake_id}")
def delete_cake_by_id(admin: str, cake_id: int, db: Session = Depends(get_db)) -> CakeRead:
    check_admin(admin)
    check_cake(cake_id, db)
    return delete_cake(db, cake_id)


