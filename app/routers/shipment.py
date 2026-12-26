from fastapi import Query
from sqlalchemy import or_
from app.schemas.shipment import ShipmentStatus
from app.schemas.tracking_history import TrackingHistoryResponse
from app.core.dependencies import require_roles
from app.services.tracking import is_valid_transition
from app.schemas.tracking_history import ShipmentStatusUpdate
from datetime import date
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.db.database import get_db
from app.models.user import User
from app.models.customer import Customer
from app.models.shipment import Shipment
from app.models.tracking_history import TrackingHistory
from app.schemas.shipment import ShipmentCreate, ShipmentResponse
from app.core.dependencies import get_current_user
from app.services.tracking import generate_tracking_number


router = APIRouter(
    prefix="/shipments",
    tags=["Shipment Management"]
)


@router.post("/", response_model=ShipmentResponse, status_code=201)
def create_shipment(
    data: ShipmentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    customer = db.query(Customer).filter(
        Customer.user_id == current_user.id
    ).first()

    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Create a customer profile first"
        )

    if data.estimated_delivery < date.today():
        raise HTTPException(
            status_code=400,
            detail="Delivery date cannot be in the past"
        )

    shipment = Shipment(
        customer_id=customer.id,
        tracking_number=generate_tracking_number(),
        package_description=data.package_description,
        weight=data.weight,
        origin_address=data.origin_address,
        destination_address=data.destination_address,
        estimated_delivery=data.estimated_delivery,
        status="created"
    )

    try:
        db.add(shipment)
        db.flush()

        history = TrackingHistory(
            shipment_id=shipment.id,
            status="created",
            location=data.origin_address,
            remarks="Shipment created successfully",
            updated_by=current_user.id
        )

        db.add(history)
        db.commit()

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Unable to create shipment. Please try again."
        )

    db.refresh(shipment)

    return shipment

@router.get("/", response_model=list[ShipmentResponse])
def get_all_shipments(
    search: str | None = Query(default=None, max_length=255),
    status: ShipmentStatus | None = None,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    query = db.query(Shipment)

    if current_user.role not in ("admin", "staff"):
        query = query.join(Customer).filter(
            Customer.user_id == current_user.id
        )

    if search:
        query = query.filter(
            or_(
                Shipment.tracking_number.icontains(search, autoescape=True),
                Shipment.package_description.icontains(search, autoescape=True)
            )
        )

    if status:
        query = query.filter(
            Shipment.status == status.value
        )

    return query.order_by(
        Shipment.id.desc()
    ).offset(skip).limit(limit).all()

@router.get("/track/{tracking_number}", response_model=ShipmentResponse)
def track_shipment(
    tracking_number: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    query = db.query(Shipment).filter(
        Shipment.tracking_number == tracking_number.strip().upper()
    )

    if current_user.role not in ("admin", "staff"):
        query = query.join(Customer).filter(
            Customer.user_id == current_user.id
        )

    shipment = query.first()

    if not shipment:
        raise HTTPException(
            status_code=404,
            detail="Shipment not found"
        )

    return shipment
@router.patch(
    "/{tracking_number}/status",
    response_model=ShipmentResponse
)
def update_shipment_status(
    tracking_number: str,
    data: ShipmentStatusUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles("admin", "staff")
    )
):
    shipment = db.query(Shipment).filter(
        Shipment.tracking_number == tracking_number.strip().upper()
    ).with_for_update().first()

    if not shipment:
        raise HTTPException(
            status_code=404,
            detail="Shipment not found"
        )

    new_status = data.status.value

    if not is_valid_transition(shipment.status, new_status):
        raise HTTPException(
            status_code=400,
            detail=f"Invalid status transition from {shipment.status} to {new_status}"
        )

    shipment.status = new_status

    history = TrackingHistory(
        shipment_id=shipment.id,
        status=new_status,
        location=data.location,
        remarks=data.remarks,
        updated_by=current_user.id
    )

    try:
        db.add(history)
        db.commit()

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Unable to update shipment status"
        )

    db.refresh(shipment)

    return shipment
@router.get(
    "/track/{tracking_number}/history",
    response_model=list[TrackingHistoryResponse]
)
def get_tracking_history(
    tracking_number: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    query = db.query(Shipment).filter(
        Shipment.tracking_number == tracking_number.strip().upper()
    )

    if current_user.role not in ("admin", "staff"):
        query = query.join(Customer).filter(
            Customer.user_id == current_user.id
        )

    shipment = query.first()

    if not shipment:
        raise HTTPException(
            status_code=404,
            detail="Shipment not found"
        )

    history = db.query(TrackingHistory).filter(
        TrackingHistory.shipment_id == shipment.id
    ).order_by(TrackingHistory.id.asc()).all()

    return history