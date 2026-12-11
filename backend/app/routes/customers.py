
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas


router = APIRouter(prefix="/customers", tags=["Customers"])


@router.post("/", response_model=schemas.CustomerResponse, status_code=201)
def create_customer(
    customer: schemas.CustomerCreate,
    db: Session = Depends(get_db)
):
    existing_national_id = db.query(models.Customer).filter(
        models.Customer.national_id == customer.national_id
    ).first()

    if existing_national_id:
        raise HTTPException(
            status_code=409,
            detail="A customer with this National ID already exists"
        )

    existing_phone = db.query(models.Customer).filter(
        models.Customer.phone_number == customer.phone_number
    ).first()

    if existing_phone:
        raise HTTPException(
            status_code=409,
            detail="A customer with this phone number already exists"
        )

    new_customer = models.Customer(
        full_name=customer.full_name,
        national_id=customer.national_id,
        phone_number=customer.phone_number
    )

    db.add(new_customer)
    db.commit()
    db.refresh(new_customer)

    return new_customer


@router.get("/{customer_id}/transfers",
            response_model=list[schemas.TransferResponse])
def get_customer_transfers(
    customer_id: int,
    status: str | None = Query(default=None),
    db: Session = Depends(get_db)
):
    customer = db.query(models.Customer).filter(
        models.Customer.id == customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    query = db.query(models.Transfer).filter(
        models.Transfer.customer_id == customer_id
    )

    if status:
        query = query.filter(
            models.Transfer.status == status.upper()
        )

    transfers = query.order_by(
        models.Transfer.created_at.desc(),
        models.Transfer.id.desc()
    ).all()

    return transfers
