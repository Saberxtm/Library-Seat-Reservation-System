# Library Seat Reservation System

## 1. Project Overview

The Library Seat Reservation System helps university students reserve study seats in the library, view reservations and cancel existing bookings.

The project aims to reduce the time students spend searching for available study spaces and prevent duplicate seat reservations.

## 2. Implemented Functionality

- View library seats.
- Create seat reservations.
- View existing reservations.
- Cancel reservations.
- Reject reservations for nonexistent seats.
- Prevent duplicate bookings for the same seat, date and time.
- Generate reservation confirmation notifications.
- Generate reservation cancellation notifications.
- Prevent duplicate notifications during repeated event delivery.

## 3. Technologies

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | REST API |
| Swagger UI | Interactive API interface |
| SQLAlchemy | Object-relational mapping |
| SQLite | Database |
| Uvicorn | Application server |
| Pytest | Automated testing |
| Mermaid | Architecture diagrams |
| Git and GitHub | Version control |

## 4. Architecture

The system uses a layered monolithic architecture with in-process event-driven communication.

The Repository pattern separates business logic from database operations.

The EventBus separates notification processing from reservation creation and cancellation.

### Main Components

- main.py: API endpoints and request handling.
- services.py: Reservation business logic.
- repository.py: Database operations.
- models.py: Database model and constraints.
- database.py: Database configuration.
- events.py: Domain events and event bus.
- consumers.py: Notification and cancellation consumers.
- create_tables.py: Database initialization.

### Architecture Changes Since Milestone 3

- Introduced ReservationCreated and ReservationCancelled events.
- Introduced an in-process EventBus.
- Implemented idempotent notification consumers.
- Added reservation cancellation.
- Configured SQLite for simplified local deployment.
- Added database integration and resilience tests.

## 5. Repository Structure

```text
Library-Seat-Reservation-System/
    backend/
        main.py
        services.py
        repository.py
        models.py
        database.py
        events.py
        consumers.py
        create_tables.py
        requirements.txt
        tests/
            test_reservations.py
            test_events.py
            test_cancellation.py
            test_repository.py
    frontend/
        README.md
    docs/
        architecture.md
        deployment.md
        security.md
        observability.md
        diagrams/
            container-diagram.md
            component-diagram.md
            deployment-diagram.md
        adr/
            ADR-001.md
            ADR-002-Reservation-Repository.md
            ADR-003.md
            ADR-004.md
    .gitignore
    README.md
```

## 6. Installation and Local Deployment

### Requirements

- Python 3.8.6 (tested version)
- Git
- pip
- Web browser

### Clone the Repository

```bash
git clone -b milestone-4 https://github.com/Saberxtm/Library-Seat-Reservation-System.git
cd Library-Seat-Reservation-System/backend
```

### Create a Virtual Environment

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Activate on Linux or macOS:

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Initialize the Database

```bash
python create_tables.py
```

### Start the Application

```bash
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Application URL: http://127.0.0.1:8000

Swagger UI: http://127.0.0.1:8000/docs

No external database server or environment variables are required for the current prototype.

No separate build command is required.

## 7. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Application status |
| GET | /seats | View library seats |
| POST | /reservations | Create reservation |
| GET | /reservations | View reservations |
| DELETE | /reservations/{reservation_id} | Cancel reservation |
| GET | /notifications | View notifications |

## 8. Automated Testing

Run the following command from the backend directory:

```bash
python -m pytest -v
```

Latest verified test result:

```text
10 passed in 0.29s
```

| Test | Protected Behavior |
|---|---|
| test_successful_reservation | Successful reservation creation |
| test_invalid_seat | Invalid seat rejection |
| test_double_booking | Duplicate booking prevention |
| test_successful_reaction | Reservation confirmation notification |
| test_duplicate_delivery | Duplicate notification prevention |
| test_successful_cancellation | Successful cancellation and notification |
| test_duplicate_cancellation_event | Repeated cancellation event protection |
| test_database_persistence | Real database persistence |
| test_database_duplicate_booking | Database uniqueness and rollback |
| test_database_cancellation | Database record deletion |

Database integration tests use isolated temporary SQLite databases.

[Test Source Code](backend/tests/)

## 9. Project Documentation

- [Architecture Documentation](docs/architecture.md)
- [Container Diagram](docs/diagrams/container-diagram.md)
- [Component Diagram](docs/diagrams/component-diagram.md)
- [Deployment Diagram](docs/diagrams/deployment-diagram.md)
- [Architecture Decision Records](docs/adr/)
- [Deployment Instructions](docs/deployment.md)
- [Security Plan](docs/security.md)
- [Observability Plan](docs/observability.md)

### Architecture Decision Records

- [ADR-001: Layered Architecture](docs/adr/ADR-001.md)
- [ADR-002: Repository Pattern](docs/adr/ADR-002-Reservation-Repository.md)
- [ADR-003: Event-Driven Communication](docs/adr/ADR-003.md)
- [ADR-004: Idempotent Event Consumers](docs/adr/ADR-004.md)

## 10. Security and Observability

Implemented controls include seat validation, duplicate-booking prevention, database uniqueness constraints and request structure validation.

Authentication, ownership verification and role-based authorization are planned improvements.

Uvicorn provides HTTP access logs and application error output. Additional application logging and monitoring metrics are described in the observability plan.

## 11. Team Contributions

| Member | Student ID | Contribution | Repository Evidence |
|---|---|---|---|
| Dias | 240107070 | Problem definition and functional requirements | [README update](https://github.com/Saberxtm/Library-Seat-Reservation-System/commit/9761469) |
| Kazbekbi | 240107060 | Initial container diagram and system boundaries | [Container diagram](https://github.com/Saberxtm/Library-Seat-Reservation-System/commit/823e87e) |
| Yerassyl | 240107092 | Initial architecture decision documentation | [Architecture decision record](https://github.com/Saberxtm/Library-Seat-Reservation-System/commit/f84ba94) |
| Assylbek | 240107068 | Repository management, event-driven implementation, database integration tests and final documentation | [Creation event](https://github.com/Saberxtm/Library-Seat-Reservation-System/commit/387e4bc), [Cancellation event](https://github.com/Saberxtm/Library-Seat-Reservation-System/commit/a9d8280), [Integration tests](https://github.com/Saberxtm/Library-Seat-Reservation-System/commit/5c55c45) |

The original team responsibilities are recorded in the project documentation. Repository changes were uploaded through a shared contributor account. Individual contributions should be confirmed by the team.

## 12. Known Limitations

- Authentication and authorization are not implemented.
- Notifications and processed event IDs are stored in memory and are lost after application restart.
- Event publication and database operations are not atomic.
- Event processing does not support persistent messaging or automatic retries.
- Reservations use exact time slots rather than arbitrary overlapping time intervals.
- A separate production frontend is not implemented.
- Python 3.8 is no longer supported with security updates.
- The system is intended for local academic demonstration.

## 13. AI Use Disclosure

AI assisted with explaining architectural concepts, suggesting automated tests, preparing project documentation. The implementation and test results were checked locally during development.