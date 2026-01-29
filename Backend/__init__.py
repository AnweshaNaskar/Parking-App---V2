from flask import Flask
from db import db
from utils.init_admin import create_admin
from flask import Flask
from flask_jwt_extended import JWTManager

def create_app():
    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///parking.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # JWT CONFIG 🔐
    app.config["JWT_SECRET_KEY"] = "change-this-secret"

    db.init_app(app)
    jwt = JWTManager(app)

    with app.app_context():
        from models.parking_lot import ParkingLot 
        from models.booking import Booking
        from models.parking_spot import ParkingSpot
        from models.user import User

        db.create_all()
        create_admin()
    
    from routes.auth_routes import auth_bp
    from routes.booking_routes import booking_bp
    from routes.admin_routes import admin_bp
    from routes.user_routes import user_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(user_bp, url_prefix="/user")
    app.register_blueprint("booking_bp", __name__, url_prefix="/bookings")
    app.register_blueprint(admin_bp)

    return app
