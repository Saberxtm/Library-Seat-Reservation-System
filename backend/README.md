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
- Allow one seat per student per time slot.
- Validate reservation dates and time slots.
- Cancel reservations.
- Publish reservation events.
- Process confirmation and cancellation notifications.
- Store application data persistently.
- Serve the web frontend.

## Main Components

- main.py: API endpoints, request validation and frontend hosting.
- exceptions.py: Reservation error types mapped to HTTP status codes.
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

<<<<<<< ours
Latest locally verified result:

21 passed in 1.90s.
=======
The tests use temporary SQLite databases, so DB_PASSWORD and a running PostgreSQL server are not required.
>>>>>>> theirs

## Application URLs

- Frontend: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs

## Further Documentation

- [Project README](../README.md)
- [Architecture](../docs/architecture.md)
- [Deployment Instructions](../docs/deployment.md)
