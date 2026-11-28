from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "application": "Employee Management Portal",
        "status": "Running",
        "message": "Welcome to SecureGate Employee Portal"
    })

@app.route("/api/employees")
def employees():
    return jsonify([
        {"id": 1, "name": "Amit", "department": "IT"},
        {"id": 2, "name": "Priya", "department": "HR"}
    ])

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
# Developer account security workflow test
