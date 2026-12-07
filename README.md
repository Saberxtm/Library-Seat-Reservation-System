# Library Seat Reservation System

## 1. Project Overview

The Library Seat Reservation System helps university students reserve study seats in the library, view available seats, manage reservations and cancel existing bookings.

The project aims to reduce the time students spend searching for available study spaces and prevent duplicate seat reservations.

The system provides a visual web interface connected to a FastAPI backend and a persistent PostgreSQL database.

## 2. Implemented Functionality

- Access the system through a visual web interface.
- Enter a student ID to view personal reservations and notifications.
- View library seats and their availability.
- Select a reservation date and time.
- Select available seats through the visual interface.
- View total, available and reserved seat statistics.
- Create seat reservations.
- View existing reservations.
- Cancel reservations.
- Reject reservations for nonexistent seats.
- Prevent duplicate bookings for the same seat, date and time.
- Prevent a student from reserving more than one seat in the same time slot.
- Reject past dates, passed time slots and times outside 08:00–20:00 full-hour slots.
- Generate reservation confirmation notifications.
- Generate reservation cancellation notifications.
- Prevent duplicate notifications during repeated event delivery.
- Store library seats, reservations and notifications in PostgreSQL.
- Preserve stored information across application restarts.
- Preserve processed event IDs through database uniqueness constraints.
- Automatically refresh seat availability on the frontend.

## 3. Technologies

| Technology | Purpose |
|---|---|
| HTML | Frontend structure |
| CSS | Frontend styling and responsive layout |
| JavaScript | User interaction and API communication |
| Python | Backend programming language |
| FastAPI | REST API |
| Swagger UI | Interactive API documentation and testing |
| SQLAlchemy | Object-relational mapping |
| PostgreSQL 18 | Persistent relational database |
| psycopg2 | Python PostgreSQL database driver |
| SQLite | Isolated automated database testing |
| Uvicorn | Application server |
| Pytest | Automated testing |
| Mermaid | Architecture diagrams |
| Git and GitHub | Version control |

## 4. Architecture

The system uses a layered monolithic architecture with in-process event-driven communication.

The frontend communicates with the backend through REST API requests using JSON.

The backend processes requests, validates business rules and communicates with PostgreSQL through repositories.

The Repository Pattern separates business logic from database operations.

Dependency Injection allows services and event consumers to receive their dependencies externally.

The EventBus separates notification processing from reservation creation and cancellation.

### System Architecture

```mermaid
flowchart TD
    Student["Student"]
    Frontend["Web Frontend<br/>HTML, CSS, JavaScript"]
    Backend["Backend Application<br/>Python, FastAPI"]
    Database[("PostgreSQL 18<br/>Seats, Reservations, Notifications")]

    Student -->|Uses| Frontend
    Frontend -->|REST API / JSON| Backend
    Backend -->|SQLAlchemy / psycopg2| Database
```

### Main Components

- main.py: API endpoints, request handling and frontend hosting.
- services.py: Reservation business logic.
- repository.py: Reservation, seat and notification database operations.
- models.py: Database models, relationships and constraints.
- database.py: PostgreSQL database configuration.
- events.py: Domain events and event bus.
- consumers.py: Reservation confirmation and cancellation consumers.
- exceptions.py: Reservation error types mapped to HTTP status codes.
- create_tables.py: Database table creation and initial seat configuration.
- index.html: Visual frontend structure.
- style.css: Frontend styling and responsive layout.
- script.js: Frontend interaction and REST API communication.

### Implemented Design Patterns

#### Repository Pattern

Separates database operations from business logic.

The system includes:

- ReservationRepository
- SeatRepository
- NotificationRepository

#### Dependency Injection

Allows services and consumers to receive repository dependencies instead of creating them internally.

This improves modularity and makes automated testing easier.

#### Publisher-Subscriber Pattern

The EventBus publishes reservation events to subscribed consumers.

The system supports two domain events:

- ReservationCreated
- ReservationCancelled

Consumers react to these events and store the corresponding notifications.

### Architecture Changes Since Milestone 3

- Introduced ReservationCreated and ReservationCancelled events.
- Introduced an in-process EventBus.
- Implemented idempotent notification consumers.
- Added reservation cancellation.
- Added database integration and resilience tests.

### Architecture Changes After Milestone 4

- Replaced SQLite with PostgreSQL for the running application.
- Added a visual frontend using HTML, CSS and JavaScript.
- Connected the frontend to the existing FastAPI endpoints.
- Introduced persistent storage for library seats.
- Introduced persistent storage for notifications.
- Introduced persistent event idempotency using unique event IDs.
- Added separate repositories for seats and notifications.
- Added database password configuration through environment variables.
- Added automated persistence tests.
- Updated architecture and deployment diagrams.
- Increased the automated test suite from 10 to 12 tests.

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
        exceptions.py
        create_tables.py
        requirements.txt

        frontend/
            index.html
            style.css
            script.js

        tests/
            test_reservations.py
            test_events.py
            test_cancellation.py
            test_repository.py
            test_persistence.py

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

        evidence/

    .gitignore
    README.md
```

## 6. Database Design

The application uses PostgreSQL 18 as its persistent database.

PostgreSQL runs independently of the FastAPI application as a database service.

Unlike in-memory Python lists and sets, PostgreSQL stores records on disk. Stored information remains available after the application stops or restarts.

### Database Configuration

| Parameter | Value |
|---|---|
| Database Management System | PostgreSQL |
| Database Name | library_db |
| Host | localhost |
| Port | 5432 |
| Username | postgres |
| Password | DB_PASSWORD environment variable |

The database password is not stored directly in the source code.

Every connection setting can be changed through environment variables, without editing the code:

| Variable | Default |
|---|---|
| DB_USER | postgres |
| DB_PASSWORD | (empty) |
| DB_HOST | localhost |
| DB_PORT | 5432 |
| DB_NAME | library_db |
| DATABASE_URL | Overrides all of the above when set |

DB_PASSWORD is only needed to run the application against PostgreSQL. The automated tests use temporary SQLite databases and do not need it.

### Database Tables

#### seats

Stores available library seats.

| Column | Description |
|---|---|
| id | Unique seat identifier |
| number | Library seat number |

#### reservations

Stores active student reservations.

| Column | Description |
|---|---|
| id | Unique reservation identifier |
| student_id | Student identifier |
| seat_id | Reserved seat identifier |
| date | Reservation date |
| time | Reservation time |

A database uniqueness constraint prevents duplicate reservations for the same combination of seat_id, date and time.

A second unique index (unique_student_reservation) prevents the same student from holding more than one seat for the same date and time. create_tables.py adds this index to existing databases as well.

The seat_id column references the seats table through a foreign key.

#### notifications

Stores reservation confirmation and cancellation notifications.

| Column | Description |
|---|---|
| id | Unique notification identifier |
| event_id | Unique domain event identifier |
| reservation_id | Related reservation identifier |
| student_id | Student identifier |
| message | Notification message |
| event_type | Created or cancelled event |

The event_id column has a uniqueness constraint that prevents the same event from generating multiple notifications.

Notifications remain stored after the associated reservation is cancelled.

### Entity Relationship Diagram

```mermaid
erDiagram
    SEATS ||--o{ RESERVATIONS : contains

    SEATS {
        int id PK
        int number UK
    }

    RESERVATIONS {
        int id PK
        int student_id
        int seat_id FK
        string date
        string time
    }

    NOTIFICATIONS {
        int id PK
        string event_id UK
        int reservation_id
        int student_id
        string message
        string event_type
    }
```

Notifications store reservation identifiers as historical references without a foreign key constraint, allowing notification history to remain available after reservation deletion.

## 7. Installation and Local Deployment

### Requirements

- Python 3.8.6 (tested development version)
- PostgreSQL 18
- Git
- pip
- Web browser

Python 3.8 was used during development. A supported Python version is recommended for future development.

### Step 1. Clone the Repository

```bash
git clone -b frontend-postgresql https://github.com/Saberxtm/Library-Seat-Reservation-System.git
cd Library-Seat-Reservation-System
```

### Step 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Activate on Linux or macOS:

```bash
source .venv/bin/activate
```

### Step 3. Install Dependencies

For the tested Python 3.8 environment:

```bash
python -m pip install --upgrade "pip==25.0.1"
python -m pip install --upgrade setuptools wheel
```

Install project dependencies:

```bash
python -m pip install -r backend/requirements.txt
```

If the PostgreSQL driver fails to install on Python 3.8 for Windows, install the compatible binary package:

```bash
python -m pip install --only-binary=:all: psycopg2-binary==2.9.9
```

### Step 4. Configure PostgreSQL

Install PostgreSQL 18 and ensure that the database service is running.

On Windows PowerShell, check the PostgreSQL service:

```powershell
Get-Service *postgres*
```

Connect to PostgreSQL:

```powershell
& "C:\Program Files\PostgreSQL\18\bin\psql.exe" -U postgres -h localhost -p 5432
```

Create the application database if it does not already exist:

```sql
CREATE DATABASE library_db;
```

Exit PostgreSQL:

```sql
\q
```

### Step 5. Configure the Database Password

On Windows PowerShell:

```powershell
$env:DB_PASSWORD = Read-Host "Enter PostgreSQL password"
```

On Linux or macOS:

```bash
read -s DB_PASSWORD
export DB_PASSWORD
```

The environment variable must be configured in each new terminal session before running the application.

Do not commit the database password to GitHub.

### Step 6. Initialize the Database

From the project root, execute:

```bash
python backend/create_tables.py
```

Expected output:

```text
Database tables created successfully!
Library seats initialized successfully!
```

The initialization script creates the following tables:

- seats
- reservations
- notifications

It also initializes three library seats:

- Seat 101
- Seat 102
- Seat 103

Running the initialization script again does not delete existing database records.

### Step 7. Start the Application

```bash
cd backend
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Expected output:

```text
Uvicorn running on http://127.0.0.1:8000
Application startup complete.
```

### Step 8. Open the Application

Student Web Interface:

http://127.0.0.1:8000

Swagger API Documentation:

http://127.0.0.1:8000/docs

The frontend is served directly by FastAPI.

No separate frontend server, Node.js installation or frontend build command is required.

### Deployment Option

Option B вЂ” Reproducible local deployment.

The application can be deployed locally using Python, PostgreSQL and the provided installation instructions.

The PostgreSQL database runs independently of the application and stores information persistently.

Docker is not required for the current deployment.

## 8. Frontend Interface

The system provides a visual web interface for university students.

### Main Interface Features

- Student ID input.
- Reservation date selection.
- Reservation time selection.
- Visual library seat selection.
- Total seat statistics.
- Available seat statistics.
- Reserved seat statistics.
- Reservation confirmation button.
- Personal reservation list.
- Reservation cancellation button.
- Confirmation and cancellation notification history.
- Responsive layout for different screen sizes.

### Seat Statuses

| Color | Status |
|---|---|
| Green | Available |
| Red | Reserved |
| Blue | Selected |

### Frontend Communication

The frontend uses the JavaScript Fetch API to communicate with FastAPI.

The frontend does not communicate directly with PostgreSQL.

All database operations are performed through backend repositories.

Seat availability is automatically refreshed every 10 seconds.

### Reservation Workflow

1. The student enters a student ID.
2. The student selects a date and time.
3. The frontend displays seat availability.
4. The student selects an available seat.
5. The student confirms the reservation.
6. JavaScript sends a POST request to FastAPI.
7. The backend validates the reservation.
8. The repository saves the reservation in PostgreSQL.
9. The EventBus publishes a ReservationCreated event.
10. The notification consumer saves a confirmation notification.
11. The frontend refreshes the seat availability, reservations and notifications.

## 9. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Open the student web interface |
| GET | /seats | Retrieve library seats |
| POST | /reservations | Create a reservation |
| GET | /reservations | Retrieve existing reservations |
| DELETE | /reservations/{reservation_id} | Cancel a reservation |
| GET | /notifications | Retrieve confirmation and cancellation notifications |
| GET | /docs | Open Swagger API documentation |

### Example Reservation Request

```json
{
    "student_id": 12345,
    "seat_id": 1,
    "date": "2026-12-15",
    "time": "10:00"
}
```

### HTTP Response Codes

| Status Code | Description |
|---|---|
| 200 OK | Successful retrieval or cancellation |
| 201 Created | Reservation created successfully |
| 404 Not Found | Seat or reservation does not exist |
| 409 Conflict | Seat is already reserved, or the student already has a reservation in that time slot |
| 422 Unprocessable Entity | Invalid request structure, invalid student ID, past date, passed time slot or time outside 08:00–20:00 full-hour slots |

## 10. Automated Testing

Run the following command from the backend directory:

```bash
python -m pytest tests -v
```

Run the tests and record the latest result here:

```text
<<<<<<< ours
21 passed in 1.90s
=======
<number> passed
>>>>>>> theirs
```

The test suite does not require DB_PASSWORD or a running PostgreSQL server.

### Implemented Tests

| Test | Protected Behavior |
|---|---|
| test_successful_reservation | Successful reservation creation |
| test_invalid_seat | Invalid seat rejection |
| test_double_booking | Duplicate booking prevention |
| test_successful_reaction | Reservation confirmation notification |
| test_duplicate_delivery | Duplicate notification prevention |
| test_successful_cancellation | Successful cancellation and notification |
| test_duplicate_cancellation_event | Repeated cancellation event protection |
| test_database_persistence | Database record storage and retrieval |
| test_database_duplicate_booking | Database uniqueness and rollback |
| test_database_cancellation | Database record deletion |
| test_reservation_survives_restart | Reservation persistence across database reconnections |
| test_notification_survives_restart | Notification persistence and idempotency across database reconnections |
| test_frontend_available | Frontend HTML delivery |
| test_get_seats | Seat retrieval through API |
| test_create_reservation_api | Reservation and notification integration |
| test_duplicate_reservation_api | HTTP 409 duplicate booking rejection |
| test_invalid_seat_api | HTTP 404 invalid seat rejection |
| test_invalid_student_id_api | HTTP 422 student ID validation |
| test_invalid_date_api | HTTP 422 date validation |
| test_invalid_time_api | HTTP 422 time validation |
| test_cancel_reservation_api | Cancellation and notification integration |
| test_student_double_booking | One seat per student per time slot (business logic) |
| test_failing_consumer_does_not_break_reservation | A failing event consumer does not break a saved reservation |
| test_database_student_double_booking | One seat per student per time slot (database index) |
| test_database_cancel_missing_reservation | Cancelling a nonexistent reservation is rejected |
| test_frontend_available | Frontend HTML delivery |
| test_get_seats | Seat retrieval through API |
| test_create_reservation_api | Reservation and notification integration |
| test_duplicate_reservation_api | HTTP 409 duplicate booking rejection |
| test_invalid_seat_api | HTTP 404 invalid seat rejection |
| test_invalid_student_id_api | HTTP 422 student ID validation |
| test_invalid_date_api | HTTP 422 date validation |
| test_invalid_time_api | HTTP 422 time validation |
| test_cancel_reservation_api | Cancellation and notification integration |

### Testing Strategy

Unit tests use fake repositories and in-memory notification consumers to isolate business logic.

API tests use the FastAPI TestClient to verify endpoints, HTTP status codes and request validation.

Database integration and persistence tests use isolated temporary SQLite databases to avoid modifying real PostgreSQL records.

The persistence tests close and recreate database connections to verify that stored records remain available.

The notification persistence test also delivers the same event after recreating the consumer and verifies that duplicate notifications are not generated.

PostgreSQL-specific behavior and full application restart persistence should additionally be verified through manual integration testing.

[Test Source Code](backend/tests/)

## 11. Manual System Verification

### Test 1: Successful Reservation

- Open the frontend.
- Enter a student ID.
- Select a date, time and available seat.
- Confirm the reservation.

Expected result:

- The reservation is created successfully.
- The selected seat becomes reserved.
- The reservation appears in the student's reservation list.
- A confirmation notification appears.

### Test 2: Duplicate Booking Prevention

- Create a reservation.
- Attempt to reserve the same seat for the same date and time.

Expected result:

- The frontend marks the seat as unavailable.
- The backend rejects duplicate requests with HTTP 409 Conflict.

### Test 3: Cancellation

- Select an existing reservation.
- Click Cancel.

Expected result:

- The reservation is removed.
- The seat becomes available for the original time slot.
- A cancellation notification is generated.

### Test 4: Database Persistence

- Create a reservation.
- Stop the FastAPI application.
- Restart the application.
- Open the frontend and enter the same student ID.

Expected result:

- The reservation remains available.
- Confirmation and cancellation notification history remains available.
- Previously reserved seats remain unavailable for their reserved time slots.

### Test 5: Direct PostgreSQL Verification

Connect to PostgreSQL:

```powershell
& "C:\Program Files\PostgreSQL\18\bin\psql.exe" -U postgres -h localhost -d library_db
```

Execute:

```sql
SELECT * FROM seats;
SELECT * FROM reservations;
SELECT * FROM notifications;
```

Expected result:

- Library seats are stored in PostgreSQL.
- Active reservations are stored in PostgreSQL.
- Confirmation and cancellation notifications are stored in PostgreSQL.

## 12. Project Documentation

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

## 13. Security and Observability

### Implemented Security Controls

- Seat validation.
- Duplicate-booking prevention.
- Database uniqueness constraints.
- Foreign key constraints.
- Request structure validation.
- Database password configuration through environment variables.
- Separation between frontend and database access.
- Date and time validation (no past dates, passed slots or times outside opening hours).
- One reservation per student per time slot.
- Parameterized database operations through SQLAlchemy.

Authentication, ownership verification and role-based authorization remain planned improvements.

Student ID input is used for demonstration purposes and does not provide secure authentication.

### Observability

Uvicorn provides HTTP access logs and application error output.

Useful system metrics include:

- Number of successful reservations.
- Number of rejected duplicate reservations.
- Number of cancelled reservations.
- API response time.
- Database connection failures.
- Notification processing failures.

Additional application logging and monitoring metrics are described in the observability plan.

These additional metrics are proposed monitoring improvements and are not all collected automatically by the current implementation.

## 14. Team Contributions

| Member | Student ID | Contribution | Repository Evidence |
|---|---|---|---|
| Dias | 240107070 | Problem definition and functional requirements | [README update](https://github.com/Saberxtm/Library-Seat-Reservation-System/commit/9761469) |
| Kazbekbi | 240107060 | Initial container, component diagrams and system boundaries | [Container diagram](https://github.com/Saberxtm/Library-Seat-Reservation-System/commit/823e87e) |
| Yerassyl | 240107092 | Initial architecture decision documentation | [Architecture decision record](https://github.com/Saberxtm/Library-Seat-Reservation-System/commit/f84ba94) |
| Assylbek | 240107068 | Repository management, event-driven implementation, database integration tests, frontend implementation, PostgreSQL integration and final documentation | [Creation event](https://github.com/Saberxtm/Library-Seat-Reservation-System/commit/387e4bc), [Cancellation event](https://github.com/Saberxtm/Library-Seat-Reservation-System/commit/a9d8280), [Integration tests](https://github.com/Saberxtm/Library-Seat-Reservation-System/commit/5c55c45) |

## 15. Known Limitations

- Authentication and authorization are not implemented.
- Student ID input does not verify the student's identity.
- Reservation ownership is not enforced by the backend.
- Event publication and database operations are not atomic. If a notification consumer fails, the error is logged and the reservation is kept, but the notification is not retried.
- Reservation and notification operations use separate database transactions.
- The EventBus operates in memory and does not support persistent messaging or automatic retries.
- Reservations use exact time slots rather than arbitrary overlapping time intervals.
- Cancelled reservations are deleted, while their notifications remain stored.
- The frontend currently supports a simplified library layout.
- The frontend uses predefined reservation time slots.
- Automated database integration tests use SQLite rather than PostgreSQL.
- PostgreSQL requires a running database service for application access.
- The local deployment uses the PostgreSQL administrative account; a restricted database account is recommended for production.
- Python 3.8 is no longer supported with security updates.
- Existing records from the previous SQLite database are not automatically migrated.
- The system is intended for local academic demonstration.
- Public cloud deployment is not implemented.

## 16. Future Improvements

- Integrate university Single Sign-On authentication.
- Implement role-based access control.
- Restrict students to their own reservation and notification records.
- Add an administration dashboard.
- Support additional library floors and study areas.
- Add persistent reservation history.
- Implement email or SMS notifications.
- Implement reliable event delivery using the Transactional Outbox Pattern.
- Add automated PostgreSQL integration tests.
- Introduce database backup and recovery procedures.
- Add application monitoring and structured logging.
- Upgrade to a supported Python version.
- Deploy the application to a cloud environment.

## 17. AI Use Disclosure

AI assisted with explaining architectural concepts, suggesting implementation approaches, generating and reviewing code, preparing automated tests, developing the frontend, configuring PostgreSQL and preparing project documentation.

The implementation and automated test results were checked locally during development.
