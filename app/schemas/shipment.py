from datetime import datetime, date
from enum import Enum
from pydantic import BaseModel, Field, ConfigDict


class ShipmentStatus(str, Enum):
    CREATED = "created"
    PICKED_UP = "picked_up"
    IN_TRANSIT = "in_transit"
    OUT_FOR_DELIVERY = "out_for_delivery"
    DELIVERED = "delivered"


class ShipmentCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    package_description: str = Field(
        min_length=2, max_length=255
    )
    weight: float = Field(gt=0, allow_inf_nan=False)
    origin_address: str = Field(
        min_length=5, max_length=255
    )
    destination_address: str = Field(
        min_length=5, max_length=500
    )
    estimated_delivery: date


class ShipmentResponse(BaseModel):
    id: int
    customer_id: int
    tracking_number: str
    package_description: str
    weight: float
    origin_address: str
    destination_address: str
    status: ShipmentStatus
    estimated_delivery: date
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)