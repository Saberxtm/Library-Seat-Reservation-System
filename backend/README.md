# Backend - Library Seat Reservation System

## Status

Implemented academic prototype.

## Technology Stack

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- psycopg2
- Uvicorn
- Pytest

## Responsibilities

- Retrieve library seats.
- Create reservations.
- Validate seat identifiers.
- Prevent duplicate bookings.
- Cancel reservations.
- Publish reservation events.
- Process confirmation and cancellation notifications.
- Store application data persistently.
- Serve the web frontend.

## Main Components

- main.py: API endpoints and frontend hosting.
- services.py: Business logic.
- repository.py: Database operations.
- models.py: Database models.
- database.py: PostgreSQL configuration.
- events.py: Domain events and EventBus.
- consumers.py: Notification processing.
- create_tables.py: Database initialization.

## Running the Backend

Ensure PostgreSQL is running and configure DB_PASSWORD.

```powershell
$env:DB_PASSWORD = Read-Host "Enter PostgreSQL password"
python create_tables.py
python -m uvicorn main:app --reload
```

Run these commands from the backend directory.

## Automated Tests

```powershell
python -m pytest tests -v
```

Latest locally verified result:

12 passed in 0.71s.

## Application URLs

- Frontend: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs

## Further Documentation

- [Project README](../README.md)
- [Architecture](../docs/architecture.md)
- [Deployment Instructions](../docs/deployment.md)