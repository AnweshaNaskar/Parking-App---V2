from datetime import datetime
from db import db
class Booking(db.Model):
    __tablename__ = "bookings"

    id = db.Column(db.Integer, primary_key=True)

    spot_id = db.Column(
        db.Integer,
        db.ForeignKey("parking_spots.id"),
        nullable=False
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    parking_timestamp = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow
    )

    leaving_timestamp = db.Column(db.DateTime, nullable=True)

    parking_cost = db.Column(db.Float, nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)
