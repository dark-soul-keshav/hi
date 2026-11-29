from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/verify", methods=["GET"])
def verify():
    return jsonify({
        "code": "svc-b788b2263b"
    })

@app.route("/", methods=["GET"])
def home():
    return jsonify({"status": "running"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)