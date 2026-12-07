# Observability Plan

## Overview

Observability helps the development team investigate
reservation problems, database errors and event processing
failures.

## Current Observability

Uvicorn provides:

- Server startup messages.
- HTTP access logs.
- HTTP response status codes.
- Application error output.

The GET /notifications endpoint provides access to
persistent confirmation and cancellation notifications.

PostgreSQL records can also be inspected directly.

## Planned Application Logs

| Event | Log Level |
|---|---|
| Reservation created | INFO |
| Reservation cancelled | INFO |
| Invalid seat request | WARNING |
| Duplicate booking rejected | WARNING |
| Duplicate event ignored | INFO |
| Database connection failure | ERROR |
| Notification processing failure | ERROR |

Logs should include timestamps, reservation IDs and event IDs
where applicable.

Passwords and unnecessary personal information must not be
included in logs.

## Planned Metrics

| Metric | Purpose |
|---|---|
| Successful reservations | Monitor system usage |
| Rejected reservations | Identify booking conflicts |
| Cancellation count | Monitor reservation changes |
| Database errors | Detect database problems |
| Notification failures | Detect event processing problems |
| API response time | Monitor performance |

## Failure Detection

### Database Failure

If PostgreSQL becomes unavailable, database operations
cannot be completed.

Developers should inspect application errors and the
PostgreSQL service status.

### Duplicate Booking

The API rejects duplicate reservations with HTTP 409 Conflict.

### Notification Failure

A reservation may be committed successfully while its
notification fails because the operations use separate
transactions.

## Persistence

Notification records and unique event IDs are stored in
PostgreSQL and remain available after application restarts.

## Known Limitations

- Custom monitoring metrics are not implemented.
- Automated alerts are not implemented.
- Distributed tracing is not implemented.
- Durable event delivery and automatic retries
  are not implemented.