
# Deployment Diagram

```mermaid
flowchart TD
    User["Student / User"]

    subgraph Computer["Local Computer"]
        Browser["Web Browser / Swagger UI"]

        subgraph Runtime["Python Virtual Environment"]
            Server["Uvicorn Server"]
            API["FastAPI Application"]
            Events["In-process EventBus and Consumers"]

            Server --> API
            API --> Events
        end

        DB[("SQLite File - library.db")]

        Browser -->|"HTTP - localhost:8000"| Server
        API -->|"SQLAlchemy"| DB
    end

    User --> Browser
```

The system is deployed locally on a computer with Python
and the required dependencies installed.

Uvicorn runs the FastAPI application on port 8000.

The SQLite database is stored as a local file.

Event processing and notification storage operate inside
the backend process.

No external message broker, authentication provider or
separate frontend server is currently required.
