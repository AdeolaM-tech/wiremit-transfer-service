

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas


router = APIRouter(prefix="/customers", tags=["Customers"])


@router.post("/", response_model=schemas.CustomerResponse, status_code=201)
def create_customer(
    customer: schemas.CustomerCreate,
    db: Session = Depends(get_db)
):
    # Check whether the National ID already exists
    existing_national_id = db.query(models.Customer).filter(
        models.Customer.national_id == customer.national_id
    ).first()

    if existing_national_id:
        raise HTTPException(
            status_code=409,
            detail="A customer with this National ID already exists"
        )

    # Check whether the phone number already exists
    existing_phone = db.query(models.Customer).filter(
        models.Customer.phone_number == customer.phone_number
    ).first()

    if existing_phone:
        raise HTTPException(
            status_code=409,
            detail="A customer with this phone number already exists"
        )

    # Create the new customer
    new_customer = models.Customer(
        full_name=customer.full_name,
        national_id=customer.national_id,
        phone_number=customer.phone_number
    )

    db.add(new_customer)
    db.commit()
    db.refresh(new_customer)

    return new_customer
