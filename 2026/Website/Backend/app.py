from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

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

    print(f"[Subscribe] Received email: {email}")

    return jsonify({
        "ok": True,
        "message": "Thanks! Your email was received."
    }), 201

if __name__ == "__main__":
    app.run(debug=True, port=5050)