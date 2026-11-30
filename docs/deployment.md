# Deployment Instructions

## Deployment Option

The Library Seat Reservation System supports reproducible local deployment.

## Required Software

- Python 3.8.6 (currently tested version)
- Git
- Python pip
- Web browser

A separate database server is not required.

## 1. Clone the Repository

```bash
git clone -b milestone-4 https://github.com/Saberxtm/Library-Seat-Reservation-System.git
cd Library-Seat-Reservation-System
cd backend
```

## 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

## 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

## 4. Initialize the Database

```bash
python create_tables.py
```

The application automatically creates the SQLite database and required reservation table if they do not exist.

## 5. Build

No separate compilation or build command is required because the backend is implemented in Python.

## 6. Run Automated Tests

```bash
python -m pytest -v
```

Expected result: 10 passed.

The repository integration tests use temporary SQLite databases to avoid modifying application data.

## 7. Start the Application

```bash
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

## 8. Access the Application

Application URL: http://127.0.0.1:8000

API documentation: http://127.0.0.1:8000/docs

OpenAPI specification: http://127.0.0.1:8000/openapi.json

## Environment Variables

No environment variables are required for the current local prototype.

The SQLite database connection is configured in database.py.

## Database

SQLite stores reservation records in the backend/library.db file.

The database file is generated locally and is excluded from version control.

## Security Considerations

The server binds to localhost for local demonstration. The current prototype does not implement authentication or authorization and should not be exposed publicly.

## Deployment Diagram

[View Deployment Diagram](diagrams/deployment-diagram.md)

## Known Limitations

- Notifications and processed event IDs are stored in memory.
- Notification history is lost when the application restarts.
- No separate production frontend is implemented.
- The application is intended for local academic demonstration rather than production deployment.