from datetime import datetime
from db import db

class ParkingSpot(db.Model):
    __tablename__ = "parking_spots"

    id = db.Column(db.Integer, primary_key=True)

    lot_id = db.Column(
        db.Integer,
        db.ForeignKey("parking_lots.id"),
        nullable=False
    )

    status = db.Column(
        db.String(1),
        nullable=False,
        default="A"
    )
    # A = Available, O = Occupied

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    bookings = db.relationship("Booking", backref="parking_spot", lazy=True)
