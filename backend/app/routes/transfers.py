
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas
from app.fee_calculator import calculate_fee


router = APIRouter(prefix="/transfers", tags=["Transfers"])


@router.post("/", response_model=schemas.TransferResponse, status_code=201)
def create_transfer(
    transfer: schemas.TransferCreate,
    db: Session = Depends(get_db)
):
    customer = db.query(models.Customer).filter(
        models.Customer.id == transfer.customer_id
    ).first()

    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    recipient = db.query(models.Recipient).filter(
        models.Recipient.id == transfer.recipient_id,
        models.Recipient.customer_id == transfer.customer_id
    ).first()

    if not recipient:
        raise HTTPException(
            status_code=404,
            detail="Recipient not found for this customer"
        )

    if transfer.amount < 10 or transfer.amount > 1000:
        raise HTTPException(
            status_code=400,
            detail="Transfer amount must be between $10 and $1,000"
        )

    fee = calculate_fee(transfer.amount)
    total = transfer.amount + fee

    new_transfer = models.Transfer(
        customer_id=transfer.customer_id,
        recipient_id=transfer.recipient_id,
        amount=transfer.amount,
        fee=fee,
        total=total,
        status="PENDING"
    )

    db.add(new_transfer)
    db.commit()
    db.refresh(new_transfer)

    return new_transfer


@router.get("/{transfer_id}", response_model=schemas.TransferResponse)
def get_transfer(transfer_id: int, db: Session = Depends(get_db)):
    transfer = db.query(models.Transfer).filter(
        models.Transfer.id == transfer_id
    ).first()

    if not transfer:
        raise HTTPException(status_code=404, detail="Transfer not found")

    return transfer


@router.patch(
    "/{transfer_id}/cancel",
    response_model=schemas.TransferResponse
)
def cancel_transfer(transfer_id: int, db: Session = Depends(get_db)):
    transfer = db.query(models.Transfer).filter(
        models.Transfer.id == transfer_id
    ).first()

    if not transfer:
        raise HTTPException(status_code=404, detail="Transfer not found")

    if transfer.status != "PENDING":
        raise HTTPException(
            status_code=409,
            detail="Only pending transfers can be cancelled"
        )

    transfer.status = "CANCELLED"

    db.commit()
    db.refresh(transfer)

    return transfer
