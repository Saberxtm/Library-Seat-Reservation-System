
# Deployment Diagram

```mermaid
flowchart TD
    subgraph Client["User Device"]
        Browser["Web Browser"]
    end

    subgraph Windows["Windows Host"]
        subgraph Python["Python Virtual Environment"]
            Server["Uvicorn / Port 8000"]
            App["FastAPI Application"]
            Static["HTML, CSS, JavaScript"]

            Server --> App
            App --> Static
        end

        subgraph PostgreSQL["PostgreSQL Windows Service"]
            DB[("library_db<br/>Port 5432")]
            Disk["Persistent Disk Storage"]

            DB --> Disk
        end

        App -->|SQLAlchemy / TCP| DB
    end

    Browser -->|HTTP| Server

The system is deployed locally on a computer with Python
and the required dependencies installed.

Uvicorn runs the FastAPI application on port 8000.

The SQLite database is stored as a local file.

Event processing and notification storage operate inside
the backend process.

No external message broker, authentication provider or
separate frontend server is currently required.
