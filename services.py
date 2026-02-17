from models import Cab, Ride
from threading import Lock

lock = Lock()

def assign_cab(db, passenger):

    with lock:

        cabs = db.query(Cab).filter(Cab.is_active == True).all()

        for cab in cabs:
            if cab.available_seats > 0 and passenger.luggage_count <= cab.max_luggage:

                cab.available_seats -= 1
                passenger.status = "assigned"

                ride = Ride(cab_id=cab.id, passenger_id=passenger.id)
                db.add(ride)
                db.commit()

                return cab.id

        new_cab = Cab(total_seats=4, available_seats=3, max_luggage=10)
        db.add(new_cab)
        db.commit()
        db.refresh(new_cab)

        ride = Ride(cab_id=new_cab.id, passenger_id=passenger.id)
        db.add(ride)
        db.commit()

        return new_cab.id
