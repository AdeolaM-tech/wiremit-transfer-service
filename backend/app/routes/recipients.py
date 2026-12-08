
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas


router = APIRouter(prefix="/recipients", tags=["Recipients"])


@router.post("/", response_model=schemas.RecipientResponse, status_code=201)
def create_recipient(
    recipient: schemas.RecipientCreate,
    db: Session = Depends(get_db)
):
    # Check whether the customer exists
    customer = db.query(models.Customer).filter(
        models.Customer.id == recipient.customer_id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    # Check whether the National ID already exists
    existing_national_id = db.query(models.Recipient).filter(
        models.Recipient.national_id == recipient.national_id
    ).first()

    if existing_national_id:
        raise HTTPException(
            status_code=409,
            detail="A recipient with this National ID already exists"
        )

    # Check whether the phone number already exists
    existing_phone = db.query(models.Recipient).filter(
        models.Recipient.phone_number == recipient.phone_number
    ).first()

    if existing_phone:
        raise HTTPException(
            status_code=409,
            detail="A recipient with this phone number already exists"
        )

    # Create the recipient
    new_recipient = models.Recipient(
        customer_id=recipient.customer_id,
        full_name=recipient.full_name,
        national_id=recipient.national_id,
        phone_number=recipient.phone_number
    )

    db.add(new_recipient)
    db.commit()
    db.refresh(new_recipient)

    return new_recipient
