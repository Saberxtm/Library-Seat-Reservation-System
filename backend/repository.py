from sqlalchemy.exc import IntegrityError
from models import Reservation, Seat, Notification
from database import SessionLocal
from exceptions import (
    SeatNotFound,
    SeatAlreadyReserved,
    StudentAlreadyBooked,
    ReservationNotFound
)


class ReservationRepository:

    def get_all(self):
        with SessionLocal() as db:
            reservations = db.query(Reservation).all()

            return [
                {
                    "id": r.id,
                    "student_id": r.student_id,
                    "seat_id": r.seat_id,
                    "date": r.date,
                    "time": r.time
                }
                for r in reservations
            ]

    def save(self, reservation):
        with SessionLocal() as db:
            new_reservation = Reservation(
                student_id=reservation["student_id"],
                seat_id=reservation["seat_id"],
                date=reservation["date"],
                time=reservation["time"]
            )

            db.add(new_reservation)

            try:
                db.commit()

            except IntegrityError:
                db.rollback()
                raise self._conflict_reason(db, reservation)

            db.refresh(new_reservation)

            return {
                "id": new_reservation.id,
                "student_id": new_reservation.student_id,
                "seat_id": new_reservation.seat_id,
                "date": new_reservation.date,
                "time": new_reservation.time
            }

    @staticmethod
    def _conflict_reason(db, reservation):
        # Work out which database constraint rejected the insert,
        # so the API can return an accurate error message.
        slot = db.query(Reservation).filter_by(
            date=reservation["date"],
            time=reservation["time"]
        )

        if slot.filter_by(
            seat_id=reservation["seat_id"]
        ).first() is not None:
            return SeatAlreadyReserved()

        if slot.filter_by(
            student_id=reservation["student_id"]
        ).first() is not None:
            return StudentAlreadyBooked()

        if db.get(Seat, reservation["seat_id"]) is None:
            return SeatNotFound()

        return SeatAlreadyReserved()

    def delete(self, reservation_id):
        with SessionLocal() as db:
            reservation = db.query(Reservation).filter(
                Reservation.id == reservation_id
            ).first()

            if reservation is None:
                raise ReservationNotFound()

            result = {
                "id": reservation.id,
                "student_id": reservation.student_id,
                "seat_id": reservation.seat_id,
                "date": reservation.date,
                "time": reservation.time
            }

            db.delete(reservation)
            db.commit()

            return result


class SeatRepository:

    def get_all(self):
        with SessionLocal() as db:
            seats = db.query(Seat).order_by(Seat.id).all()

            return [
                {
                    "id": seat.id,
                    "number": seat.number
                }
                for seat in seats
            ]


class NotificationRepository:

    def save(self, event, message, event_type):
        with SessionLocal() as db:
            existing = db.query(Notification).filter_by(
                event_id=event.eventId
            ).first()

            if existing:
                return

            notification = Notification(
                event_id=event.eventId,
                student_id=event.studentId,
                reservation_id=event.reservationId,
                message=message,
                event_type=event_type
            )

            db.add(notification)

            try:
                db.commit()
            except IntegrityError:
                db.rollback()

                if db.query(Notification).filter_by(
                    event_id=event.eventId
                ).first() is None:
                    raise

    def get_all(self, event_type):
        with SessionLocal() as db:
            notifications = db.query(Notification).filter_by(
                event_type=event_type
            ).order_by(Notification.id).all()

            return [
                {
                    "studentId": n.student_id,
                    "reservationId": n.reservation_id,
                    "message": n.message
                }
                for n in notifications
            ]