
# Component Diagram

```mermaid
flowchart TD
    UI["Web Frontend"]

    subgraph Backend["FastAPI Modular Monolith"]
        API["API Controllers"]
        Service["Reservation Service"]
        Bus["Event Bus"]
        RC["Reservation Consumer"]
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

    DB[("PostgreSQL")]

    UI --> API
    RR --> DB
    SR --> DB
    NR --> DB

ReservationService validates business rules and coordinates
reservation operations.

ReservationRepository handles database persistence.

After a successful database operation, ReservationService publishes
an event through EventBus.

NotificationConsumer handles ReservationCreated events.
CancellationConsumer handles ReservationCancelled events.

Both consumers use event IDs to prevent repeated processing
within the running application process.
