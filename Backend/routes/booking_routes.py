from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime

from db import db
from models.booking import Booking
from models.parking_spot import ParkingSpot
from models.parking_lot import ParkingLot
booking_bp = Blueprint("booking_bp", __name__, url_prefix="/bookings")

@booking_bp.route("/<int:lot_id>", methods=["POST"])
@jwt_required()
def book_spot(lot_id):
    user = get_jwt_identity()
    user_id = user["id"]

    # prevent multiple active bookings by same user
    active_booking = Booking.query.filter_by(
        user_id=user_id,
        leaving_timestamp=None
    ).first()

    if active_booking:
        return {"error": "You already have an active booking"}, 400

    # find available spot
    spot = (
        ParkingSpot.query
        .filter_by(lot_id=lot_id, status="A")
        .with_for_update()  # 🔒 prevents race condition
        .first()
    )

    if not spot:
        return {"error": "No available spots"}, 400

    try:
        spot.status = "O"

        booking = Booking(
            user_id=user_id,
            spot_id=spot.id,
            parking_timestamp=datetime.utcnow()
        )

        db.session.add(booking)
        db.session.commit()

        return {
            "message": "Spot booked successfully",
            "booking_id": booking.id,
            "spot_id": spot.id
        }, 201

    except Exception as e:
        db.session.rollback()
        return {"error": str(e)}, 500

@booking_bp.route("/release/<int:booking_id>", methods=["POST"])
@jwt_required()
def release_spot(booking_id):
    user = get_jwt_identity()
    user_id = user["id"]

    booking = Booking.query.get_or_404(booking_id)

    if booking.user_id != user_id:
        return {"error": "Unauthorized"}, 403

    if booking.leaving_timestamp:
        return {"error": "Spot already released"}, 400

    booking.leaving_timestamp = datetime.utcnow()

    duration_hours = (
        booking.leaving_timestamp - booking.parking_timestamp
    ).total_seconds() / 3600

    price_per_hour = booking.spot.lot.price
    booking.parking_cost = round(duration_hours * price_per_hour, 2)

    booking.spot.status = "A"

    db.session.commit()

    return {
        "message": "Spot released",
        "duration_hours": round(duration_hours, 2),
        "total_cost": booking.parking_cost
    }

@booking_bp.route("/", methods=["GET"])
@jwt_required()
def my_bookings():
    user = get_jwt_identity()
    user_id = user["id"]

    bookings = Booking.query.filter_by(user_id=user_id).all()

    return jsonify([
        {
            "booking_id": b.id,
            "lot": b.spot.lot.prime_location_name,
            "spot_id": b.spot_id,
            "start": b.parking_timestamp.isoformat(),
            "end": b.leaving_timestamp.isoformat() if b.leaving_timestamp else None,
            "cost": b.parking_cost
        }
        for b in bookings
    ])


