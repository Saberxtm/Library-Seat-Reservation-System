# Frontend - Library Seat Reservation System

## Status

Implemented.

## Location

The frontend source files are located in `backend/frontend/`:

- index.html: Page structure.
- style.css: Styling and responsive layout.
- script.js: User interaction and REST API communication.

## Technology

HTML, CSS and JavaScript. No framework, Node.js or build step is required.

The original plan to use React was replaced by plain HTML, CSS and JavaScript to keep the prototype simple.

## How It Runs

FastAPI serves the frontend directly:

- `/` returns index.html.
- `/static/` serves style.css and script.js.

Start the backend and open http://127.0.0.1:8000.

## Features

- Student ID input.
- Date and time slot selection (past time slots are disabled).
- Visual seat selection with available, reserved and selected states.
- Seat statistics.
- Reservation creation and cancellation.
- Personal reservation list and notification history.
- Automatic refresh every 10 seconds.

## Not Implemented

- Library staff seat management (planned future improvement).

## Further Documentation

- [Project README](../README.md)
