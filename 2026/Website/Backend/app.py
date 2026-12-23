from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from pathlib import Path 
import json

DATA_DIR = Path(__file__).parent / "data"
DATA_FILE = DATA_DIR / "subscribers.json"

app = Flask(__name__)
CORS(app)

def load_subscribers_from_file():
    if DATA_FILE.exists():
        try:
            with DATA_FILE.open("r", encoding="utf-8") as file:
                data = json.load(file)

            if isinstance(data, list):
                return data

        except Exception as error:
            print("[Subscribers] Could not read subscribers.json:", error)

    return []


def save_subscribers_to_file(items):
    try:
        DATA_DIR.mkdir(exist_ok=True)

        with DATA_FILE.open("w", encoding="utf-8") as file:
            json.dump(items, file, indent=2)

    except Exception as error:
        print("[Subscribers] Could not write subscribers.json:", error)

# Load saved emails, or start with an empty list
subscribers = load_subscribers_from_file()

print(f"[Subscribers] Loaded {len(subscribers)} from JSON.")

@app.route("/")
def home():
    return render_template("index.html")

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
    save_subscribers_to_file(subscribers)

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

@app.get("/subscribers.json")
def subscribers_json():
    return jsonify(subscribers)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050)