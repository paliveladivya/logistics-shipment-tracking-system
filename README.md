
# Logistics and Shipment Tracking System

## Project Overview

The Logistics and Shipment Tracking System is a backend REST API application designed to manage customers, shipments and delivery tracking.

The system allows users to register, log in, create shipments and track their delivery status using automatically generated tracking numbers. Authorized staff members and administrators can update shipment statuses and maintain tracking history.

## Domain

Logistics and Supply Chain Management

## Technologies Used

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- JWT Authentication
- Argon2 Password Hashing
- Swagger UI
- Pytest
- Git and GitHub

## Key Features

- User registration and login
- JWT-based authentication
- Role-based authorization
- Customer profile management
- Shipment creation and management
- Automatic tracking number generation
- Shipment status updates
- Complete shipment tracking history
- Estimated delivery dates
- Search, filtering and pagination
- Input validation and error handling
- Relational database management
- Automated testing

## Shipment Lifecycle

Created → Picked Up → In Transit → Out for Delivery → Delivered

The system validates status transitions to prevent invalid shipment updates.

## User Roles

| Role | Permissions |
|---|---|
| Customer | Manage own profile, create shipments and track own shipments |
| Staff | View customers and shipments, update shipment status |
| Admin | Access staff-level shipment and customer management operations |

## Database Structure

The application uses PostgreSQL with four relational tables.

| Table | Purpose |
|---|---|
| users | Stores user accounts and authentication details |
| customers | Stores customer profile information |
| shipments | Stores shipment details and delivery status |
| tracking_history | Stores shipment status history |

### Database Relationships

- User to Customer: One-to-One (optional customer profile)
- Customer to Shipments: One-to-Many
- Shipment to Tracking History: One-to-Many
- User to Tracking History: One-to-Many

## Project Structure

```text
logistics_shipment_tracking/
├── app/
│   ├── core/
│   ├── db/
│   ├── models/
│   ├── routers/
│   ├── schemas/
│   ├── services/
│   └── main.py
├── outputs/
├── tests/
│   ├── test_api.py
│   └── test_tracking.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | /auth/register | Register a user |
| POST | /auth/login | User login |
| GET | /auth/me | Retrieve current user profile |

### Customer Management

| Method | Endpoint | Description |
|---|---|---|
| POST | /customers/ | Create customer profile |
| GET | /customers/me | Retrieve own customer profile |
| PUT | /customers/me | Update own customer profile |
| GET | /customers/ | Retrieve all customers |
| GET | /customers/{customer_id} | Retrieve customer by ID |

### Shipment Management

| Method | Endpoint | Description |
|---|---|---|
| POST | /shipments/ | Create a shipment |
| GET | /shipments/ | List, search and filter shipments |
| GET | /shipments/track/{tracking_number} | Track shipment |
| PATCH | /shipments/{tracking_number}/status | Update shipment status |
| GET | /shipments/track/{tracking_number}/history | Retrieve tracking history |

## Installation and Setup

### 1. Clone the repository

Clone this repository using its GitHub URL and open the project folder.

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate on Windows CMD:

```bash
venv\Scripts\activate.bat
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Create a PostgreSQL database named `logistics_db`.

Copy `.env.example` to a new file named `.env` and configure the database credentials.

Generate a JWT secret key using:

```bash
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Add the generated key to the `.env` file.

### 5. Initialize database tables

```bash
python -m app.db.init_db
```

### 6. Run the application

```bash
python -m uvicorn app.main:app --reload
```

### 7. Access Swagger UI

http://127.0.0.1:8000/docs

### 8. Configure a local staff account

Register a fictional staff account through the registration endpoint.

Public registration creates customer accounts by default. For local demonstration purposes, the database administrator can assign the staff role through PostgreSQL.

## Security Features

- Argon2 password hashing
- JWT access tokens with expiration
- Role-based access control
- Customer data isolation
- Protected API endpoints
- Environment-based credential configuration
- Input validation
- Database transaction management

## Automated Testing

Run the tests using:

```bash
python -m pytest tests/ -v
```

Test results: 11 passed.

The automated tests cover tracking number generation, status transitions, API availability, authentication requirements and registration validation.

## Project Outputs

### Swagger UI

![Swagger UI](outputs/swagger_ui.png)

### User Registration

![User Registration](outputs/user_registration.png)

### Customer Profile

![Customer Profile](outputs/customer_profile.png)

### Shipment Details

![Shipment Details](outputs/shipment_details.png)

### Delivered Shipment Status

![Delivered Status](outputs/delivered_status.png)

### Tracking History

![Tracking History](outputs/tracking_history.png)

### Shipment Search

![Shipment Search](outputs/shipment_search.png)

### Status Filtering

![Status Filtering](outputs/status_filtering.png)

### Role-Based Authorization

![Role Authorization](outputs/role_authorization.png)

### PostgreSQL Database Tables

![Database Tables](outputs/database_tables.png)

### Automated Test Results

![Automated Tests](outputs/automated_tests.png)

## Future Enhancements

- Real-time GPS tracking
- Email and SMS delivery notifications
- Frontend dashboard
- Docker containerization
- Cloud deployment
- Automated database integration testing
- Database migrations
- Dedicated administrator management endpoints

## Project Conclusion

This project demonstrates practical backend development skills through REST API design, authentication, authorization, relational database management, business logic implementation and automated testing.

It is a portfolio backend application developed to simulate real-world logistics and shipment management operations.
