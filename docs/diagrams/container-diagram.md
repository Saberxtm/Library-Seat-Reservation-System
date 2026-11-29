
# Container Diagram

```mermaid
flowchart TD
    User["Student / User"]

    subgraph System["Library Seat Reservation System"]
        API["FastAPI Backend<br/>Python, REST API, Swagger UI"]
        DB[("SQLite Database<br/>Reservation records")]
    end

    User -->|"HTTP / Swagger UI"| API
    API -->|"SQLAlchemy"| DB
```

The user interacts with the system through Swagger UI or HTTP requests.
The FastAPI backend handles reservation creation, cancellation,
seat validation and notifications.

SQLite stores reservation records using SQLAlchemy.

The event bus and notification consumers run inside the backend
process. They are not independently deployed services.
