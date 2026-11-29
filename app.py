from flask import Flask, request, jsonify
from numbers import Real
import math

app = Flask(__name__)

# LEVEL 1: Verification
@app.route("/verify", methods=["GET"])
def verify():
    return jsonify({
        "code": "svc-b788b2263b"
    })


# LEVEL 2 + 3: Process and Validate JSON
@app.route("/total", methods=["POST"])
def total():

    # Check valid JSON
    if not request.is_json:
        return jsonify({"error": "Invalid JSON"}), 400

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON"}), 400

    # Check items exists
    if "items" not in data:
        return jsonify({"error": "Missing items"}), 400

    items = data["items"]

    # Check items is a list
    if not isinstance(items, list):
        return jsonify({"error": "Items must be a list"}), 400

    result = 0

    # Validate each item
    for item in items:

        if not isinstance(item, dict):
            return jsonify({"error": "Invalid item"}), 400

        price = item.get("price")
        qty = item.get("qty")
        sku = item.get("sku")

        # Validate price
        if (isinstance(price, bool) or
            not isinstance(price, Real) or
            not math.isfinite(price) or
            price < 0):

            return jsonify({"error": "Invalid price"}), 400

        # Validate quantity
        if (isinstance(qty, bool) or
            not isinstance(qty, Real) or
            not math.isfinite(qty) or
            qty < 1 or
            not float(qty).is_integer()):

            return jsonify({"error": "Invalid quantity"}), 400

        # Straw is free
        if sku == "straw":
            price = 0

        result += price * qty

    # Add service fee only if items exist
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
