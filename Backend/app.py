from __init__ import create_app
from flask_cors import CORS
app = create_app()

@app.route('/')
def home():
    return "Parking App is running 🚗"

CORS(app)

if __name__ == "__main__":
    app.run(debug=True)
