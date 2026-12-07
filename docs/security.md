# Security Plan
 
## Overview
 
The Library Seat Reservation System is currently a local academic prototype. Security controls focus on protecting reservation data, preventing invalid operations and maintaining database integrity.
 
## Security Risks and Controls
 
| Risk | Control | Status |
|---|---|---|
| Multiple students reserve the same seat at the same date and time | Business-rule validation and database uniqueness constraint | Implemented |
| A student reserves a nonexistent seat | Validate seat ID before saving the reservation | Implemented |
| A student reserves a past date, an already started time slot or a time outside opening hours | Pydantic request validation (full-hour slots between 08:00 and 20:00, no past dates or passed slots) | Implemented |
| One student blocks several seats in the same time slot | Business-rule validation and database unique index on student_id, date and time | Implemented |
| An unauthenticated user creates or cancels reservations | University authentication and protected API endpoints | Planned |
| A student cancels another student's reservation | Verify reservation ownership before cancellation | Planned |
| An unauthorized user accesses reservation and notification data | Restrict access according to authenticated user identity and role | Planned |
 
## Additional Security Controls
 
- SQLAlchemy ORM is used for database operations instead of constructing SQL queries from user input.
- Local database files and environment files are excluded from version control using .gitignore.
- The application binds to localhost during local deployment.
- FastAPI and Pydantic validate incoming request structures.
- Student IDs and seat IDs must be positive integers.
- Reservation dates cannot be in the past, and time slots that have already started today are rejected.
- Reservation times must be full-hour slots between 08:00 and 20:00.
- A student can hold only one seat per date and time slot. This rule is enforced by ReservationService and by the unique_student_reservation database index.
- Invalid requests are rejected with HTTP 422, and booking conflicts with HTTP 409.
 
## Security Testing
 
The following automated tests verify existing data integrity and validation controls:
 
- test_invalid_seat
- test_double_booking
- test_database_duplicate_booking
- test_invalid_student_id_api
- test_invalid_date_api
- test_invalid_time_api
- test_student_double_booking
- test_database_student_double_booking
 
These tests verify that invalid seats, duplicate bookings, invalid student IDs, invalid dates and times, and multiple seats held by one student in the same time slot are rejected.
 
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
constraints to maintain data integrity, including a unique
index that allows only one reservation per student for each
date and time.
 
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
