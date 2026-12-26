from datetime import datetime, date
from sqlalchemy import (
    String, Integer, Float, Date, DateTime,
    ForeignKey, CheckConstraint, func
)
from sqlalchemy.orm import Mapped, mapped_column
from app.db.database import Base


class Shipment(Base):
    __tablename__ = "shipments"

    __table_args__ = (
        CheckConstraint("weight > 0", name="positive_weight"),
    )

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True
    )

    customer_id: Mapped[int] = mapped_column(
        ForeignKey("customers.id"), index=True
    )

    tracking_number: Mapped[str] = mapped_column(
        String(50), unique=True, index=True
    )

    package_description: Mapped[str] = mapped_column(
        String(255), nullable=False
    )

    weight: Mapped[float] = mapped_column(
        Float, nullable=False
    )

    origin_address: Mapped[str] = mapped_column(
        String(500), nullable=False
    )

    destination_address: Mapped[str] = mapped_column(
        String(500), nullable=False
    )

    status: Mapped[str] = mapped_column(
        String(30), default="created"
    )

    estimated_delivery: Mapped[date] = mapped_column(
        Date, nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )