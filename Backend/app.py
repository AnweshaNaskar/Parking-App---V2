from __init__ import create_app

app = create_app()

@app.route('/')
def home():
    return "Parking App is running 🚗"

if __name__ == "__main__":
    app.run(debug=True)
