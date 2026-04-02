from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime, timedelta

app = Flask(__name__)
CORS(app)

# Demo database
clients = {
    "gym_001": {
        "status": "ACTIVE",
        "trial_start": datetime.now(),
        "trial_days": 7,
        "license": False
    }
}

attendance = []

@app.route("/check_status", methods=["POST"])
def check_status():
    data = request.json
    client_id = data["client_id"]

    client = clients.get(client_id)

    if not client:
        return jsonify({"status": "BLOCKED"})

    today = datetime.now()
    trial_end = client["trial_start"] + timedelta(days=client["trial_days"])

    if today > trial_end and not client["license"]:
        return jsonify({"status": "BLOCKED", "reason": "TRIAL_EXPIRED"})

    return jsonify({"status": client["status"]})

@app.route("/mark_attendance", methods=["POST"])
def mark_attendance():
    data = request.json
    user = data["user_id"]
    today = datetime.now().date()

    # prevent duplicate
    for a in attendance:
        if a["user"] == user and a["date"] == str(today):
            return jsonify({"msg": "Already marked"})

    attendance.append({
        "user": user,
        "date": str(today),
        "time": str(datetime.now())
    })

    return jsonify({"msg": "Attendance marked"})

@app.route("/activate_license", methods=["POST"])
def activate():
    data = request.json
    if data["key"] == "SECRET123":
        clients[data["client_id"]]["license"] = True
        return jsonify({"msg": "Activated"})
    return jsonify({"msg": "Invalid key"})

app.run(debug=True)