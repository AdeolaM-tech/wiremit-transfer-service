
from sqlalchemy import (
    Column,
    Integer,
    String,
    Numeric,
    DateTime,
    ForeignKey,
    UniqueConstraint
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


# Customer model
class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    national_id = Column(String(30), unique=True, nullable=False)
    phone_number = Column(String(20), unique=True, nullable=False)
    created_at = Column(DateTime, server_default=func.now())

    transfers = relationship("Transfer", back_populates="customer")


# Recipient model
class Recipient(Base):
    __tablename__ = "recipients"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    full_name = Column(String(100), nullable=False)
    national_id = Column(String(30), nullable=False)
    phone_number = Column(String(20), nullable=False)
    created_at = Column(DateTime, server_default=func.now())

    __table_args__ = (
        UniqueConstraint("customer_id", "national_id"),
        UniqueConstraint("customer_id", "phone_number"),
    )

    transfers = relationship("Transfer", back_populates="recipient")


# Transfer model
class Transfer(Base):
    __tablename__ = "transfers"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    recipient_id = Column(Integer, ForeignKey("recipients.id"), nullable=False)
    amount = Column(Numeric(10, 2), nullable=False)
    fee = Column(Numeric(10, 2), nullable=False)
    total = Column(Numeric(10, 2), nullable=False)
    status = Column(String(20), nullable=False, default="PENDING")
    created_at = Column(DateTime, server_default=func.now())

    customer = relationship("Customer", back_populates="transfers")
    recipient = relationship("Recipient", back_populates="transfers")
