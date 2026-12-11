
from datetime import datetime
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, ConfigDict


# Customer schemas
class CustomerCreate(BaseModel):
    full_name: str
    national_id: str
    phone_number: str


class CustomerResponse(BaseModel):
    id: int
    full_name: str
    phone_number: str
    created_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


# Recipient schemas
class RecipientCreate(BaseModel):
    customer_id: int
    full_name: str
    national_id: str
    phone_number: str


class RecipientResponse(BaseModel):
    id: int
    customer_id: int
    full_name: str
    phone_number: str
    created_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)


# Transfer schemas
class TransferCreate(BaseModel):
    customer_id: int
    recipient_id: int
    amount: Decimal


class TransferResponse(BaseModel):
    id: int
    customer_id: int
    recipient_id: int
    amount: Decimal
    fee: Decimal
    total: Decimal
    status: str
    created_at: Optional[datetime] = None

    customer: CustomerResponse
    recipient: RecipientResponse

    model_config = ConfigDict(from_attributes=True)
