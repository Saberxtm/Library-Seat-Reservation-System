# Deployment Instructions

## Deployment Option

Option B - Reproducible local deployment.

## Required Software

- Python
- PostgreSQL 18
- Git
- pip
- Web browser

Python 3.8.6 was used during development.
A supported Python version is recommended for future use.

## 1. Clone the Repository

```powershell
git clone -b frontend-postgresql https://github.com/Saberxtm/Library-Seat-Reservation-System.git
cd Library-Seat-Reservation-System
```

## 2. Create a Virtual Environment

```powershell
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## 3. Install Dependencies

For the tested Python 3.8 environment:

```powershell
python -m pip install --upgrade "pip==25.0.1"
python -m pip install --upgrade setuptools wheel
python -m pip install -r backend/requirements.txt
```

## 4. Configure PostgreSQL

Ensure the PostgreSQL service is running.

```powershell
Get-Service *postgres*
```

Connect to PostgreSQL:

```powershell
& "C:\Program Files\PostgreSQL\18\bin\psql.exe" -U postgres -h localhost -p 5432
```

Create the database if it does not already exist:

```sql
CREATE DATABASE library_db;
```

Exit PostgreSQL:

```sql
\q
```

## 5. Configure Environment Variables

```powershell
$env:DB_PASSWORD = Read-Host "Enter PostgreSQL password"
```

The password must be configured in each new terminal
session. Database credentials must not be committed
to version control.

## 6. Initialize the Database

From the project root:

```powershell
python backend/create_tables.py
```

The initialization script creates the required tables
and inserts the initial library seats.

Existing records are not deleted.

## 7. Run Automated Tests

```powershell
cd backend
python -m pytest tests -v
```

Latest locally verified result:

21 passed in 1.90s.

## 8. Start the Application

```powershell
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

## 9. Access the Application

Student website:

http://127.0.0.1:8000

Swagger API documentation:

http://127.0.0.1:8000/docs

OpenAPI specification:

http://127.0.0.1:8000/openapi.json

## 10. Database Persistence

PostgreSQL runs independently as a Windows service.

Stopping FastAPI does not delete database records.

Seats, reservations and notifications are stored
persistently in PostgreSQL.

The frontend does not require a separate server or
build command.

## 11. Restarting the Application

To stop FastAPI, press Ctrl+C.

To start it again from the backend directory:

```powershell
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Stored database records remain available.

## 12. Security Considerations

The application binds to localhost.

Authentication and authorization are not implemented.

Only demonstration data should be used.

## 13. Deployment Diagram

[View Deployment Diagram](diagrams/deployment-diagram.md)
