# Observability Plan

## Overview

The observability plan helps the development team understand system behavior, detect failures and investigate reservation problems.

## Current Observability

Uvicorn provides server startup messages, HTTP access logs and application error output.

The GET /notifications endpoint allows developers to inspect confirmation and cancellation notifications during application execution.

## Planned Application Logs

The following events should be recorded using Python's logging module:

| Event | Log Level |
|---|---|
| Successful reservation creation | INFO |
| Successful reservation cancellation | INFO |
| Invalid seat request | WARNING |
| Duplicate booking rejected | WARNING |
| Duplicate event ignored | INFO |
| Database operation failure | ERROR |
| Event consumer failure | ERROR |

Logs should include timestamps, operation names, reservation IDs and event IDs where applicable.

Passwords, authentication tokens and unnecessary personal information must not be logged.

## Planned Metrics

| Metric | Purpose |
|---|---|
| Successful reservations per hour | Monitor system usage |
| Rejected reservations per hour | Identify booking conflicts |
| Database errors per hour | Detect database problems |
| Failed event processing count | Detect notification failures |
| Average API response time | Monitor application performance |

## Failure Detection

### Duplicate Booking

The application rejects the request with HTTP status 409. The rejection can be observed in HTTP access logs.

A planned warning log would provide additional information about the rejected operation.

### Database Failure

Unexpected database errors can be detected through application error output and HTTP 500 responses.

The team would investigate the database connection, database file and failed operation.

### Notification Failure

A reservation may be saved successfully while event processing fails because database persistence and event publication are separate operations.

The planned monitoring approach records event processing failures and compares successful reservation operations with generated notifications.

## Monitoring Approach

For the current prototype, the development team can inspect terminal output, API responses and notification records.

A dedicated monitoring platform is not required.

Future improvements may include structured application logging, persistent event tracking and automated alerts.

## Known Limitations

Custom application metrics, automated alerts and distributed tracing are not currently implemented.

Notification records and processed event IDs are stored in memory and are lost after application restart.