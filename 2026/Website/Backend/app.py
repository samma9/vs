from flask import Flask, request, jsonify
from flask_cors import CORS
from pathlib import Path 
import json

DATA_DIR = Path(__file__).parent / "data"
DATA_FILE = DATA_DIR / "subscribers.json"

app = Flask(__name__)
CORS(app)

# ✅ NEW: temporary storage (disappears when server stops)
subscribers = []

@app.route("/")
def home():
    return "Hello, Flask is working!"

@app.post("/subscribe")
def subscribe():
    data = request.get_json(silent=True) or {}
    email = (data.get("email") or "").strip()

    # Server-side validation
    if "@" not in email or len(email) > 100:
        return jsonify({
            "ok": False,
            "error": "Please enter a valid email."
        }), 400
    
    # ✅ Store email in memory instead of just printing
    subscribers.append(email)

    print(f"[Subscribe] Received email: {email}") # existing line
    print("Current subscribers:", subscribers)  # shows list growing

    print(f"[Subscribe] Received email: {email}")

    subscribers.append(email)

    print(f"[Subscribe] Received email: {email}") # existing line
    print("Current subscribers:", subscribers)  # shows list growing    

    return jsonify({
        "ok": True,
        "message": "Thanks! Your email was received."
    }), 201

if __name__ == "__main__":
    app.run(debug=True, port=5050)