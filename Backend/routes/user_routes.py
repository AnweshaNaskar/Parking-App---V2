from flask import Blueprint, request, jsonify
from flask_jwt_extended import (
    create_access_token,
    jwt_required,
    get_jwt_identity
)
from datetime import datetime

from db import db
from models.user import User
from models.parking_lot import ParkingLot
from models.parking_spot import ParkingSpot
from models.booking import Booking


user_bp = Blueprint("user_bp", __name__)

@user_bp.route("/users")
def users_home():
    return "User routes working 👤"

@user_bp.route("/register", methods=["POST"])
def register_user():
    data = request.get_json()

    if not data or not all(k in data for k in ("username", "email", "password")):
        return {"error": "Missing required fields"}, 400

    if User.query.filter_by(email=data["email"]).first():
        return {"error": "User already exists"}, 400

    user = User(
        username=data["username"],
        email=data["email"]
    )
    user.set_password(data["password"])

    db.session.add(user)
    db.session.commit()

    return {"message": "User registered successfully"}, 201
@user_bp.route("/login", methods=["POST"])
def login_user():
    data = request.get_json()

    user = User.query.filter_by(email=data.get("email")).first()

    if not user or not user.check_password(data.get("password")):
        return {"error": "Invalid credentials"}, 401

    access_token = create_access_token(
        identity={"id": user.id, "role": user.role}
    )

    return {
        "access_token": access_token,
        "user_id": user.id
    }
@user_bp.route("/parking-lots", methods=["GET"])
@jwt_required()
def list_parking_lots():
    lots = ParkingLot.query.all()
    response = []

    for lot in lots:
        available = ParkingSpot.query.filter_by(
            lot_id=lot.id, status="A"
        ).count()

        response.append({
            "id": lot.id,
            "location": lot.prime_location_name,
            "price": lot.price,
            "available_spots": available
        })

    return jsonify(response)
@user_bp.route("/book/<int:lot_id>", methods=["POST"])
@jwt_required()
def book_parking_spot(lot_id):
    user = get_jwt_identity()
    user_id = user["id"]

    spot = ParkingSpot.query.filter_by(
        lot_id=lot_id, status="A"
    ).first()

    if not spot:
        return {"error": "No available spots"}, 400

    try:
        spot.status = "O"

        booking = Booking(
            spot_id=spot.id,
            user_id=user_id,
            parking_timestamp=datetime.utcnow()
        )

        db.session.add(booking)
        db.session.commit()

        return {
            "message": "Parking spot booked",
            "spot_id": spot.id,
            "booking_id": booking.id
        }, 201

    except Exception as e:
        db.session.rollback()
        return {"error": str(e)}, 500
@user_bp.route("/release/<int:booking_id>", methods=["POST"])
@jwt_required()
def release_parking_spot(booking_id):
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

    price = booking.spot.lot.price
    booking.parking_cost = round(duration_hours * price, 2)

    booking.spot.status = "A"

    db.session.commit()

    return {
        "message": "Parking spot released",
        "total_cost": booking.parking_cost
    }
@user_bp.route("/bookings", methods=["GET"])
@jwt_required()
def user_bookings():
    user = get_jwt_identity()
    user_id = user["id"]

    bookings = Booking.query.filter_by(user_id=user_id).all()

    result = []
    for b in bookings:
        result.append({
            "booking_id": b.id,
            "lot": b.spot.lot.prime_location_name,
            "spot_id": b.spot_id,
            "start": b.parking_timestamp,
            "end": b.leaving_timestamp,
            "cost": b.parking_cost
        })

    return jsonify(result)

