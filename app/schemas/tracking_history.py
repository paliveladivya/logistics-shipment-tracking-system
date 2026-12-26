from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict
from app.schemas.shipment import ShipmentStatus


class ShipmentStatusUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    status: ShipmentStatus
    location: str = Field(min_length=2, max_length=255)
    remarks: str | None = Field(default=None, max_length=500)


class TrackingHistoryResponse(BaseModel):
    id: int
    shipment_id: int
    status: ShipmentStatus
    location: str
    remarks: str | None
    updated_by: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)