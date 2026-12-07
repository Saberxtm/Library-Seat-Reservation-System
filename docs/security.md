# Security Plan

## Overview

The Library Seat Reservation System is currently a local academic prototype. Security controls focus on protecting reservation data, preventing invalid operations and maintaining database integrity.

## Security Risks and Controls

| Risk | Control | Status |
|---|---|---|
| Multiple students reserve the same seat at the same date and time | Business-rule validation and database uniqueness constraint | Implemented |
| A student reserves a nonexistent seat | Validate seat ID before saving the reservation | Implemented |
| An unauthenticated user creates or cancels reservations | University authentication and protected API endpoints | Planned |
| A student cancels another student's reservation | Verify reservation ownership before cancellation | Planned |
| An unauthorized user accesses reservation and notification data | Restrict access according to authenticated user identity and role | Planned |

## Additional Security Controls

- SQLAlchemy ORM is used for database operations instead of constructing SQL queries from user input.
- Local database files and environment files are excluded from version control using .gitignore.
- The application binds to localhost during local deployment.
- FastAPI and Pydantic validate incoming request structures.

## Security Testing

The following automated tests verify existing data integrity and validation controls:

- test_invalid_seat
- test_double_booking
- test_database_duplicate_booking

These tests verify that invalid seats and duplicate bookings are rejected.

## Future Improvements

- Integrate university authentication.
- Implement role-based authorization.
- Verify reservation ownership before cancellation.
- Restrict access to student notifications.
- Introduce request rate limiting.
- Upgrade to a supported Python version.

## Current Limitation

Authentication and authorization are not implemented. The system should not be publicly deployed or used with real student data until these controls are introduced.

## PostgreSQL Security

The database password is provided through the DB_PASSWORD
environment variable and is not hardcoded in the application.

The database uses uniqueness constraints and foreign key
constraints to maintain data integrity.

The frontend communicates with FastAPI rather than accessing
PostgreSQL directly.

The local prototype currently uses the PostgreSQL
administrative account. A restricted application-specific
database account is recommended for production.

## Frontend Security

Student ID input is not authentication.

Filtering reservations and notifications in the frontend
does not provide authorization.

The backend must implement authentication and ownership
verification before the application can safely handle
real student data or be publicly deployed.