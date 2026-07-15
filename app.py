from flask import Flask, request, jsonify, render_template

app = Flask(__name__, template_folder="templates")

appointments = []
next_id = 1

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/appointments", methods=["GET", "POST"])
def appts():
    global next_id
    if request.method == "GET":
        return jsonify(appointments)
    data = request.get_json() or {}
    patient = (data.get("patient") or "").strip()
    doctor = (data.get("doctor") or "").strip()
    datetime_val = (data.get("datetime") or "").strip()
    if not (patient and doctor and datetime_val):
        return jsonify({"error": "missing fields"}), 400
    item = {"id": next_id, "patient": patient, "doctor": doctor, "datetime": datetime_val}
    next_id += 1
    appointments.append(item)
    return jsonify(item), 201

if __name__ == "__main__":
    app.run(debug=True)