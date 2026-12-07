from sqlalchemy import (
    Column,
    Integer,
    String,
    UniqueConstraint,
    Index,
    ForeignKey
)
from database import Base


class Seat(Base):
    __tablename__ = "seats"

    id = Column(Integer, primary_key=True)
    number = Column(Integer, unique=True, nullable=False)


class Reservation(Base):
    __tablename__ = "reservations"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, nullable=False)
    seat_id = Column(
        Integer,
        ForeignKey("seats.id"),
        nullable=False
    )
    date = Column(String, nullable=False)
    time = Column(String, nullable=False)

    __table_args__ = (
        UniqueConstraint(
            "seat_id", "date", "time",
            name="unique_seat_reservation"
        ),
        # A student can hold only one seat per time slot
        Index(
            "unique_student_reservation",
            "student_id", "date", "time",
            unique=True
        ),
    )


class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True)
    event_id = Column(String, unique=True, nullable=False)
    reservation_id = Column(Integer, nullable=False)
    student_id = Column(Integer, nullable=False)
    message = Column(String, nullable=False)
    event_type = Column(String, nullable=False)