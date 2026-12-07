from sqlalchemy import text
from sqlalchemy.exc import IntegrityError

from database import engine, Base, SessionLocal
from models import Seat, Reservation, Notification

Base.metadata.create_all(bind=engine)

# create_all() does not add new indexes to tables that already exist,
# so add the one-seat-per-student-per-slot rule to older databases.
try:
    with engine.begin() as connection:
        connection.execute(text(
            "CREATE UNIQUE INDEX IF NOT EXISTS unique_student_reservation "
            "ON reservations (student_id, date, time)"
        ))
except IntegrityError:
    print(
        "Warning: some students already hold several seats in the same "
        "time slot. Remove the duplicates and run this script again."
    )

with SessionLocal() as db:

    for seat_id, number in [(1, 101), (2, 102), (3, 103)]:

        if db.get(Seat, seat_id) is None:
            db.add(Seat(id=seat_id, number=number))

    db.commit()

print("Database tables created successfully!")
print("Library seats initialized successfully!")