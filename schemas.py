from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    created_at: datetime.time
    user_id: uuid.UUID
    user_name: str


class ReadUsers(BaseModel):
    created_at: datetime.time
    user_id: uuid.UUID
    user_name: str
    class Config:
        from_attributes = True


class Orders(BaseModel):
    created_at: datetime.time
    user_id: uuid.UUID
    product_id: uuid.UUID


class ReadOrders(BaseModel):
    created_at: datetime.time
    user_id: uuid.UUID
    product_id: uuid.UUID
    class Config:
        from_attributes = True


class Products(BaseModel):
    created_at: datetime.time
    product_id: uuid.UUID
    product_name: str


class ReadProducts(BaseModel):
    created_at: datetime.time
    product_id: uuid.UUID
    product_name: str
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    created_at: Optional[Any]=None
    user_name: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    created_at: Optional[Any]=None
    user_id: Optional[Any]=None
    user_name: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrders(BaseModel):
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PutOrdersId(BaseModel):
    id: Optional[int]=None
    created_at: Optional[Any]=None
    user_id: Optional[Any]=None
    product_id: Optional[Any]=None

    class Config:
        from_attributes = True



class PostProducts(BaseModel):
    created_at: Optional[Any]=None
    product_name: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductsId(BaseModel):
    id: Optional[int]=None
    created_at: Optional[Any]=None
    product_id: Optional[Any]=None
    product_name: Optional[str]=None

    class Config:
        from_attributes = True

