from flask import Blueprint, request
from flask_jwt_extended import create_access_token
from werkzeug.security import check_password_hash
from models.user import User

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/api/login", methods=["POST"])
def login():
    data = request.json

    user = User.query.filter_by(email=data["email"]).first()
    if not user or not check_password_hash(user.password_hash, data["password"]):
        return {"msg": "Invalid credentials"}, 401

    access_token = create_access_token(
        identity={
            "id": user.id,
            "role": user.role
        }
    )

    return {
        "access_token": access_token,
        "role": user.role
    }
