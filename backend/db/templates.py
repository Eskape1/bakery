from pydantic import BaseModel, Field, EmailStr, ConfigDict
from datetime import datetime
from typing import List

#User
class UserCreate(BaseModel):
    username : str = Field(min_length=3, max_length=15, description="Username")
    email : EmailStr
    tel_number : int | None = Field(None, ge=0, examples=['01234567'],description="8 numbers without +47")

class UserRead(BaseModel):
    id : int = Field(description="User ID")
    username : str = Field(min_length=3, max_length=15, description="Username")
    email : EmailStr

class UserUpdate(BaseModel):
    username: str | None = Field(None, min_length=3, max_length=15, description="Username")
    email: EmailStr | None = None
    tel_number: int | None = Field(None, examples=['01234567'], description="8 numbers without +47")

#Order
class OrderItemCreate(BaseModel):
    cake_id : int = Field(description="Cake id")
    quantity : int = Field(ge=1, lt=100, description="Quantity")

class OrderItemRead(OrderItemCreate):
    id: int | None = Field()
    model_config = ConfigDict(from_attributes=True)

class OrderCreate(BaseModel):
    client_email: EmailStr
    items : List[OrderItemCreate]

class OrderRead(BaseModel):
    id : int = Field(description="Order ID")
    client_id : int = Field(description="Client ID")
    total_price : float = Field(gt = 0, description="Total price")
    status: str
    items : List[OrderItemRead]
    created_at : datetime = Field(description="Created at")
    model_config = ConfigDict(from_attributes=True)

#Cake
class CakeCreate(BaseModel):
    name : str = Field(min_length=3, description="Cake name")
    weight : float = Field(gt=0, lt=10, description="Weight in kg")
    description : str | None = Field(None, description="Description")
    price : float = Field(gt=0, description="Price in NOK")

class CakeRead(CakeCreate):
    id : int = Field(description="Cake ID")

class CakeUpdate(BaseModel):
    name: str | None= Field(None, min_length=3, description="Cake name")
    weight: float  | None= Field(None, gt=0, lt=10, description="Weight in kg")
    description: str | None = Field(None, description="Description")
    price: float  | None= Field(None, gt=0, description="Price in NOK")