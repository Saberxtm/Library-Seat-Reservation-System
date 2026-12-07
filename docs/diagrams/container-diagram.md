# Container Diagram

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

## Container Responsibilities

### Student

The student interacts with the system through a visual web interface to view available seats, create reservations, cancel reservations and view notifications.

### Web Frontend

The frontend is implemented using HTML, CSS and JavaScript.

It provides visual seat selection, reservation management, seat availability statistics and notification history.

The frontend communicates with the backend through REST API requests.

### Backend Application

The FastAPI backend handles reservation creation, cancellation, seat validation, duplicate booking prevention and notification processing.

The EventBus and notification consumers run inside the backend process. They are not independently deployed services.

Swagger UI remains available for API documentation and developer testing.

### PostgreSQL Database

PostgreSQL stores library seats, reservations, notifications and unique event IDs.

The database runs independently of the FastAPI application and preserves stored information across application restarts.

The backend communicates with PostgreSQL using SQLAlchemy and psycopg2.

The frontend does not access the database directly.

## Architectural Style

The system follows a layered monolithic architecture with in-process event-driven communication.