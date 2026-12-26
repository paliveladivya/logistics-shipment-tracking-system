from datetime import datetime
from sqlalchemy import (
    Integer, String, DateTime, ForeignKey, func
)
from sqlalchemy.orm import Mapped, mapped_column
from app.db.database import Base


class TrackingHistory(Base):
    __tablename__ = "tracking_history"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True
    )

    shipment_id: Mapped[int] = mapped_column(
        ForeignKey("shipments.id"), index=True
    )

    status: Mapped[str] = mapped_column(
        String(30), nullable=False
    )

    location: Mapped[str] = mapped_column(
        String(255), nullable=False
    )

    remarks: Mapped[str | None] = mapped_column(
        String(500), nullable=True
    )

    updated_by: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )