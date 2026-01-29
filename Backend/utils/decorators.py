from flask_jwt_extended import jwt_required, get_jwt_identity
from functools import wraps

def admin_required(fn):
    @wraps(fn)
    @jwt_required()
    def wrapper(*args, **kwargs):
        identity = get_jwt_identity()
        if identity["role"] != "admin":
            return {"msg": "Admin access required"}, 403
        return fn(*args, **kwargs)
    return wrapper
