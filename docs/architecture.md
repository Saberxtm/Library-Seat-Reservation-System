# System Architecture

## 1. Architecture Overview

The Library Seat Reservation System uses a layered monolithic
architecture with in-process event-driven communication.

The frontend is implemented using HTML, CSS and JavaScript.
The backend uses Python and FastAPI. SQLAlchemy and psycopg2
provide database access to PostgreSQL.

The frontend is served directly by FastAPI and communicates
with the backend through REST API requests.

## 2. Architecture Diagrams

- [Container Diagram](diagrams/container-diagram.md)
- [Component Diagram](diagrams/component-diagram.md)
- [Deployment Diagram](diagrams/deployment-diagram.md)

## 3. Main Components

- Web Frontend: Provides visual seat selection, reservation
  management and notification history.
- API Layer: Handles HTTP requests and request validation.
- ReservationService: Implements reservation business rules.
- ReservationRepository: Manages reservation database operations.
- SeatRepository: Retrieves library seats.
- NotificationRepository: Stores and retrieves notifications.
- EventBus: Publishes domain events to subscribed consumers.
- NotificationConsumer: Handles reservation creation events.
- CancellationConsumer: Handles reservation cancellation events.
- PostgreSQL: Persistently stores seats, reservations,
  notifications and unique event identifiers.

## 4. Design Patterns

### Repository Pattern

Separates database operations from business logic.

### Dependency Injection

Services and consumers receive their dependencies externally,
allowing dependencies to be replaced during automated testing.

### Publisher-Subscriber Pattern

The ReservationService publishes events through EventBus.

Notification consumers subscribe to ReservationCreated and
ReservationCancelled events.

## 5. Persistent Database

PostgreSQL stores application data independently of the
FastAPI process.

The database contains three tables:

- seats
- reservations
- notifications

A unique constraint prevents duplicate bookings for the
same seat, date and time.

A unique event_id prevents duplicate notifications when
the same event is delivered repeatedly.

## 6. Architecture Evolution

### Milestone 3

- Introduced reservation business logic.
- Implemented the Repository Pattern.
- Added database persistence.

### Milestone 4

- Introduced in-process event-driven communication.
- Added reservation cancellation.
- Added confirmation and cancellation consumers.
- Implemented event idempotency.

### Post-Milestone 4 Improvements

- Added a visual frontend.
- Configured PostgreSQL as the application database.
- Added persistent seat and notification storage.
- Introduced database-based event idempotency.
- Added persistence tests.

## 7. Quality Attributes

- Maintainability: Separated component responsibilities.
- Testability: Fake repositories and isolated test databases.
- Reliability: Database constraints and persistent storage.
- Usability: Visual reservation interface.
- Extensibility: Additional event consumers can be introduced.
- Deployability: Reproducible local deployment.

## 8. Automated Testing

The latest locally verified result is:

21 passed in 1.90s.

Automated tests cover reservation logic, cancellation,
event handling, duplicate protection and persistence
across database reconnections.

Database integration tests use isolated SQLite databases.

## 9. Known Limitations

- Authentication and authorization are not implemented.
- Event delivery is synchronous and operates in memory.
- Database writes and event publication are not atomic.
- Automatic event retries are not implemented.
- PostgreSQL must be running for database access.
- The system is intended for local academic demonstration.
