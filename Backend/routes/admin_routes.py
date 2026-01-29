from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required,get_jwt_identity
from functools import wraps

# Import the db instance from your db.py file
from db import db 

# Import models from their individual files within the models folder
from models.parking_lot import ParkingLot
from models.parking_spot import ParkingSpot

admin_bp = Blueprint("admin_bp", __name__)

# Basic admin_required decorator implementation
def admin_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        identity = get_jwt_identity()

        if identity.get("role") != "admin":
            return {"error": "Admin access required"}, 403

        return fn(*args, **kwargs)
    return wrapper

@admin_bp.route("/admin")
def admin_home():
    return jsonify({"message": "Admin dashboard"})

@admin_bp.route("/parking-lots", methods=["POST"])
@jwt_required()
@admin_required
def create_parking_lot():
    data = request.get_json()

    # Input validation
    if not data or "number_of_spots" not in data:
        return jsonify({"error": "Missing required data"}), 400

    try:
        # Create the Parking Lot
        lot = ParkingLot(
            prime_location_name=data["prime_location_name"],
            price=data["price"],
            address=data.get("address"),
            pin_code=data.get("pin_code"),
            number_of_spots=int(data["number_of_spots"])
        )

        db.session.add(lot)
        # flush() assigns an ID to 'lot' without committing the transaction
        db.session.flush()  

        # AUTO CREATE PARKING SPOTS
        for i in range(lot.number_of_spots):
            spot = ParkingSpot(
                lot_id=lot.id
                # Add extra fields here if your ParkingSpot model requires them
            )
            db.session.add(spot)

        db.session.commit()
        return jsonify({
            "message": "Parking lot and spots created successfully",
            "lot_id": lot.id
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500

@admin_bp.route("/parking-lots", methods=["GET"])
@jwt_required()
@admin_required
def get_parking_lots():
    lots = ParkingLot.query.all()

    result = []
    for lot in lots:
        available = ParkingSpot.query.filter_by(
            lot_id=lot.id, status="A"
        ).count()

        result.append({
            "id": lot.id,
            "location": lot.prime_location_name,
            "price": lot.price,
            "total_spots": lot.number_of_spots,
            "available_spots": available
        })

    return result

@admin_bp.route("/parking-lots/<int:lot_id>", methods=["PUT"])
@jwt_required()
@admin_required
def update_parking_lot(lot_id):
    lot = ParkingLot.query.get_or_404(lot_id)
    data = request.get_json()

    new_count = data.get("number_of_spots", lot.number_of_spots)

    if new_count > lot.number_of_spots:
        # ADD SPOTS
        for _ in range(new_count - lot.number_of_spots):
            db.session.add(ParkingSpot(lot_id=lot.id))

    elif new_count < lot.number_of_spots:
        # REMOVE ONLY AVAILABLE SPOTS
        removable = ParkingSpot.query.filter_by(
            lot_id=lot.id, status="A"
        ).limit(lot.number_of_spots - new_count).all()

        if len(removable) < (lot.number_of_spots - new_count):
            return {"error": "Not enough free spots to remove"}, 400

        for spot in removable:
            db.session.delete(spot)

    lot.number_of_spots = new_count
    db.session.commit()

    return {"message": "Parking lot updated successfully"}

@admin_bp.route("/parking-lots/<int:lot_id>", methods=["DELETE"])
@jwt_required()
@admin_required
def delete_parking_lot(lot_id):
    lot = ParkingLot.query.get_or_404(lot_id)

    occupied = ParkingSpot.query.filter_by(
        lot_id=lot.id, status="O"
    ).count()

    if occupied > 0:
        return {"error": "Cannot delete lot with occupied spots"}, 400

    db.session.delete(lot)
    db.session.commit()

    return {"message": "Parking lot deleted"}
