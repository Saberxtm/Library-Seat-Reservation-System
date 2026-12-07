# Deployment Diagram

```mermaid
flowchart TD
    subgraph Windows["Local Windows Computer"]

        subgraph Client["Client Application"]
            Browser["Web Browser"]
        end

        subgraph Python["Python Virtual Environment"]
            Server["Uvicorn - Port 8000"]
            App["FastAPI Application"]
            Static["HTML, CSS, JavaScript"]

            Server --> App
            App --> Static
        end

        subgraph PostgreSQL["PostgreSQL Windows Service"]
            DB[("library_db - Port 5432")]
            Disk["Persistent Disk Storage"]

            DB --> Disk
        end

        Browser -->|HTTP| Server
        App -->|SQLAlchemy / psycopg2| DB
    end
```

## Deployment Overview

The system is deployed locally on a Windows computer with Python, PostgreSQL and the required dependencies installed.

## Deployment Components

### Web Browser

The student accesses the visual web interface through a web browser.

The frontend communicates with the FastAPI application using HTTP requests.

### Uvicorn Server

Uvicorn runs the FastAPI application on port 8000.

Application URL:

http://127.0.0.1:8000

Swagger API documentation:

http://127.0.0.1:8000/docs

### FastAPI Application

The backend handles reservation creation, cancellation, seat validation, duplicate booking prevention and notification processing.

The HTML, CSS and JavaScript frontend files are served directly by FastAPI.

The EventBus and notification consumers operate inside the backend process.

### PostgreSQL Database

PostgreSQL runs independently as a Windows service on port 5432.

The database is named library_db.

PostgreSQL permanently stores:

- Library seats.
- Active reservations.
- Confirmation notifications.
- Cancellation notifications.
- Unique event identifiers.

The database preserves stored records when the FastAPI application stops or restarts.

The backend communicates with PostgreSQL using SQLAlchemy and psycopg2.

The database password is configured using the DB_PASSWORD environment variable.

### Persistent Disk Storage

PostgreSQL stores database records on disk.

Stored records are preserved after application shutdown, database service restart and computer shutdown under normal operation.

## Deployment Option

Option B - Reproducible local deployment.

No external message broker, separate frontend server, Docker container or authentication provider is currently required.

## Deployment Limitations

- The system is deployed locally rather than in a cloud environment.
- PostgreSQL must be running when the application accesses the database.
- The application is accessible through localhost by default.
- Authentication and authorization are not implemented.
- The EventBus does not provide durable message delivery or automatic retries.