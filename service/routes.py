from flask import Flask, jsonify, request

app = Flask(__name__)

# 🔥 Data awal (biar tidak kosong & test tidak gagal)
products = [
    {"id": 0, "name": "Laptop", "category": "Elektronik", "available": True},
    {"id": 1, "name": "HP", "category": "Elektronik", "available": False},
    {"id": 2, "name": "Sepatu", "category": "Fashion", "available": True}
]

# =========================
# LIST & FILTER PRODUCTS
# =========================
@app.route("/products", methods=["GET"])
def list_products():

    name = request.args.get("name")
    category = request.args.get("category")
    available = request.args.get("available")

    result = [p for p in products if p is not None]

    if name:
        result = [p for p in result if p["name"].lower() == name.lower()]

    if category:
        result = [p for p in result if p["category"].lower() == category.lower()]

    if available:
        result = [p for p in result if str(p["available"]).lower() == available.lower()]

    return jsonify(result), 200


# =========================
# READ PRODUCT
# =========================
@app.route("/products/<int:id>", methods=["GET"])
def read_product(id):
    if id < 0 or id >= len(products) or products[id] is None:
        return jsonify({"error": "Product not found"}), 404

    return jsonify(products[id]), 200


# =========================
# UPDATE PRODUCT
# =========================
@app.route("/products/<int:id>", methods=["PUT"])
def update_product(id):
    if id < 0 or id >= len(products) or products[id] is None:
        return jsonify({"error": "Product not found"}), 404

    data = request.get_json()

    if not data:
        return jsonify({"error": "No input data provided"}), 400

    products[id].update(data)
    return jsonify(products[id]), 200


# =========================
# DELETE PRODUCT
# =========================
@app.route("/products/<int:id>", methods=["DELETE"])
def delete_product(id):
    if id < 0 or id >= len(products):
        return jsonify({"error": "Product not found"}), 404

    products[id] = None  # tandai sebagai dihapus
    return "", 204

@app.route("/")
def home():
    return {"message": "Product API is running"}, 200
# =========================
# RUN APP (optional kalau mau langsung dari sini)
# =========================
if __name__ == "__main__":
    app.run(debug=True)