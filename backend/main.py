from pathlib import Path
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from repository import (
    ReservationRepository,
    SeatRepository,
    NotificationRepository
)

from services import ReservationService

from events import (
    EventBus,
    ReservationCreated,
    ReservationCancelled
)

from consumers import (
    NotificationConsumer,
    CancellationConsumer
)


app = FastAPI(
    title="Library Seat Reservation System"
)
FRONTEND_DIR = Path(__file__).resolve().parent / "frontend"

app.mount(
    "/static",
    StaticFiles(directory=str(FRONTEND_DIR)),
    name="static"
)

repository = ReservationRepository()
seat_repository = SeatRepository()
notification_repository = NotificationRepository()

event_bus = EventBus()

notification_consumer = NotificationConsumer(
    notification_repository
)

cancellation_consumer = CancellationConsumer(
    notification_repository
)

event_bus.subscribe(
    notification_consumer,
    ReservationCreated
)

event_bus.subscribe(
    cancellation_consumer,
    ReservationCancelled
)

service = ReservationService(repository, event_bus)


class Reservation(BaseModel):
    student_id: int
    seat_id: int
    date: str
    time: str


@app.get("/")
def home():
    return FileResponse(
        FRONTEND_DIR / "index.html"
    )

@app.get("/seats")
def get_seats():
    return {
        "seats": seat_repository.get_all()
    }


@app.post("/reservations", status_code=201)
def create_reservation(reservation: Reservation):

    try:
        result = service.create(
            reservation.model_dump(),
            seat_repository.get_all()
        )

        return {
            "message": "Reservation created successfully",
            "reservation": result
        }

    except ValueError as error:

        if str(error) == "Seat not found":
            raise HTTPException(
                status_code=404,
                detail=str(error)
            )

        raise HTTPException(
            status_code=409,
            detail=str(error)
        )


@app.get("/reservations")
def get_reservations():
    return {
        "reservations": repository.get_all()
    }


@app.get("/notifications")
def get_notifications():
    return {
        "notifications": notification_repository.get_all(
            "created"
        ),
        "cancellations": notification_repository.get_all(
            "cancelled"
        )
    }


@app.delete("/reservations/{reservation_id}")
def cancel_reservation(reservation_id: int):

    try:
        result = service.cancel(reservation_id)

        return {
            "message": "Reservation cancelled successfully",
            "reservation": result
        }

    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )