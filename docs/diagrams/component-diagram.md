# Component Diagram

```mermaid
flowchart TD
    UI["Web Frontend"]

    subgraph Backend["FastAPI Layered Monolith"]
        API["API Controllers"]
        Service["Reservation Service"]
        Bus["Event Bus"]
        RC["Notification Consumer"]
        CC["Cancellation Consumer"]
        RR["Reservation Repository"]
        SR["Seat Repository"]
        NR["Notification Repository"]

        API --> Service
        API --> SR
        API --> NR
        API --> RR

        Service --> RR
        Service --> Bus

        Bus --> RC
        Bus --> CC

        RC --> NR
        CC --> NR
    end

    DB[("PostgreSQL Database")]

    UI --> API

    RR --> DB
    SR --> DB
    NR --> DB
```

## Component Responsibilities

- Web Frontend provides the visual interface for students using HTML, CSS and JavaScript.
- API Controllers receive HTTP requests and return responses.
- ReservationService validates business rules and coordinates reservation operations.
- ReservationRepository handles reservation database operations.
- SeatRepository retrieves library seats from PostgreSQL.
- NotificationRepository stores and retrieves persistent notifications.
- EventBus publishes reservation creation and cancellation events.
- NotificationConsumer handles ReservationCreated events.
- CancellationConsumer handles ReservationCancelled events.
- PostgreSQL permanently stores seats, reservations and notifications.

## Event Processing

After a successful database operation, ReservationService publishes an event through EventBus.

The corresponding consumer receives the event and saves a notification through NotificationRepository.

Unique event IDs are stored in PostgreSQL to prevent duplicate notification processing, including after application restarts.

## Design Patterns

- Repository Pattern
- Dependency Injection
- Publisher-Subscriber Pattern