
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


The user interacts with the system through Swagger UI or HTTP requests.
The FastAPI backend handles reservation creation, cancellation,
seat validation and notifications.

SQLite stores reservation records using SQLAlchemy.

The event bus and notification consumers run inside the backend
process. They are not independently deployed services.
