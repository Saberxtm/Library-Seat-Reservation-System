# System Architecture

## 1. Architecture Overview

The Library Seat Reservation System uses a layered monolithic architecture with in-process event-driven communication.

The backend is implemented using Python and FastAPI. SQLAlchemy provides database access, and SQLite stores reservation records. Users interact with the system through REST API endpoints and Swagger UI.

## 2. Architecture Diagrams

- [Container Diagram](diagrams/container-diagram.md)
- [Component Diagram](diagrams/component-diagram.md)
- [Deployment Diagram](diagrams/deployment-diagram.md)

## 3. Main Components

**API Layer:** Receives HTTP requests, validates request structures and returns responses.

**ReservationService:** Handles reservation creation, cancellation, seat validation and duplicate-booking prevention.

**ReservationRepository:** Handles database operations and separates business logic from database access.

**EventBus:** Publishes events and distributes them to subscribed consumers.

**NotificationConsumer:** Creates confirmation notifications after successful reservations.

**CancellationConsumer:** Creates notifications after successful cancellations.

**SQLite Database:** Stores reservation records and enforces unique bookings for the same seat, date and time.

## 4. Architecture Changes Since Milestone 3

### Change 1: Event-driven communication

ReservationCreated and ReservationCancelled events were introduced.

Previously, the reservation service was responsible primarily for reservation operations. The new event bus allows notification behavior to be separated from the main business logic.

This change improves maintainability, extensibility and separation of concerns. New consumers can be introduced without directly modifying the reservation service.

### Change 2: Idempotent event consumers

Both notification consumers maintain a collection of processed event IDs.

When the same event is delivered more than once, the consumer ignores the repeated event.

This change improves reliability and prevents duplicate notifications during repeated event delivery within the running application process.

### Change 3: Cancellation workflow

The system now supports reservation cancellation through a DELETE API endpoint.

After successful database deletion, the reservation service publishes a ReservationCancelled event.

This change supports the cancellation requirement while keeping notification logic separate from reservation logic.

### Change 4: Local database configuration

The current implementation uses SQLite for local deployment.

This simplifies installation and removes the need to configure a separate database server. SQLAlchemy maintains separation between the application and database access logic.

This decision improves deployment reproducibility for the academic prototype.

## 5. Quality Attributes

- Maintainability: Responsibilities are separated into API, service, repository and consumer components.
- Testability: Dependencies can be replaced with fake repositories and isolated test databases.
- Reliability: Database uniqueness constraints prevent duplicate bookings, while event consumers handle repeated events.
- Deployability: The application runs locally without requiring external infrastructure.
- Extensibility: Additional event consumers can be introduced without changing the main reservation workflow.

## 6. Automated Testing

The project contains ten passing automated tests covering reservation creation, invalid seats, duplicate bookings, cancellation, event processing, repeated event delivery and database integration.

## 7. Known Architectural Limitations

- Notifications and processed event IDs are stored in memory and are lost after application restart.
- Event delivery is synchronous and does not provide persistent messaging or automatic retries.
- Authentication and authorization are not implemented.
- The current user interface is Swagger UI rather than a separate frontend application.
- Database operations and event publication are not part of a single atomic transaction.