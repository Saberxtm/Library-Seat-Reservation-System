from database import engine, Base, SessionLocal
from models import Seat, Reservation, Notification

Base.metadata.create_all(bind=engine)

with SessionLocal() as db:

    for seat_id, number in [(1, 101), (2, 102), (3, 103)]:

        if db.get(Seat, seat_id) is None:
            db.add(Seat(id=seat_id, number=number))

    db.commit()

print("Database tables created successfully!")
print("Library seats initialized successfully!")