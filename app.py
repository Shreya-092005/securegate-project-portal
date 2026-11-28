from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "application": "Project Management Portal",
        "status": "Running",
        "message": "Welcome to SecureGate Project Portal"
    })

@app.route("/api/projects")
def projects():
    return jsonify([
        {"id": 1, "name": "SecureGate", "status": "Active"},
        {"id": 2, "name": "DevSecOps Pipeline", "status": "In Progress"}
    ])

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
