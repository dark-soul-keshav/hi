from flask import Flask, request, jsonify

app = Flask(__name__)

# LEVEL 1: Verification
@app.route("/verify", methods=["GET"])
def verify():
    return jsonify({
        "code": "svc-b788b2263b"
    })


# LEVEL 2: Process JSON
@app.route("/total", methods=["POST"])
def total():

    data = request.get_json()

    items = data.get("items", [])

    result = 0

    for item in items:
        sku = item.get("sku")
        price = item.get("price", 0)
        qty = item.get("qty", 0)

        if sku == "straw":
            price = 0

        result += price * qty

    if len(items) > 0:
        result += 15

    return jsonify({
        "total": result
    })


@app.route("/", methods=["GET"])
def home():
    return jsonify({"status": "running"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
