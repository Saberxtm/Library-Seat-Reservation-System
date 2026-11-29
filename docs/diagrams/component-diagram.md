
# Component Diagram

```mermaid
flowchart TD
    User["User / Swagger UI"]

    subgraph Backend["FastAPI Backend"]
        API["API Controllers - main.py"]
        Service["ReservationService"]
        Repo["ReservationRepository"]
        Bus["EventBus"]
        Created["NotificationConsumer"]
        Cancelled["CancellationConsumer"]

        API --> Service
        API --> Repo
        Service --> Repo
        Service -->|"Publish events"| Bus
        Bus -->|"ReservationCreated"| Created
        Bus -->|"ReservationCancelled"| Cancelled
        API -->|"Read notifications"| Created
        API -->|"Read cancellations"| Cancelled
    end

    DB[("SQLite Database")]

    User --> API
    Repo -->|"SQLAlchemy"| DB
```

ReservationService validates business rules and coordinates
reservation operations.

ReservationRepository handles database persistence.

After a successful database operation, ReservationService publishes
an event through EventBus.

NotificationConsumer handles ReservationCreated events.
CancellationConsumer handles ReservationCancelled events.

Both consumers use event IDs to prevent repeated processing
within the running application process.
