from fastapi import FastAPI
from app.routers import auth, customer, shipment

app = FastAPI(
    title="Logistics and Shipment Tracking System",
    description="REST API for managing shipments and tracking delivery status.",
    version="1.0.0"
)

app.include_router(auth.router)
app.include_router(customer.router)
app.include_router(shipment.router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Logistics and Shipment Tracking System",
        "status": "running"
    }