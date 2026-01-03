from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory cart
cart = {}

# -------------------------
# Add item to cart
# -------------------------
@app.route('/cart/add', methods=['POST'])
def add_to_cart():
    data = request.json

    if not data:
        return jsonify({"error": "Invalid data"}), 400

    item_id = data.get("itemId")
    name = data.get("name")
    price = data.get("price")
    quantity = data.get("quantity")

    if not item_id or not name or price is None or quantity is None:
        return jsonify({"error": "Missing fields"}), 400

    if item_id in cart:
        cart[item_id]["quantity"] += quantity
    else:
        cart[item_id] = {
            "name": name,
            "price": price,
            "quantity": quantity
        }

    return jsonify({"message": "Item added successfully"}), 200


# -------------------------
# View cart
# -------------------------
@app.route('/cart', methods=['GET'])
def view_cart():
    total_price = 0
    items = []

    for item_id, item in cart.items():
        item_total = item["price"] * item["quantity"]
        total_price += item_total

        items.append({
            "itemId": item_id,
            "name": item["name"],
            "price": item["price"],
            "quantity": item["quantity"],
            "total": item_total
        })

    return jsonify({
        "items": items,
        "totalPrice": total_price
    }), 200


# -------------------------
# Delete item
# -------------------------
@app.route('/cart/<item_id>', methods=['DELETE'])
def delete_item(item_id):
    if item_id not in cart:
        return jsonify({"error": "Item not found"}), 404

    del cart[item_id]
    return jsonify({"message": "Item deleted"}), 200


# -------------------------
# Run app
# -------------------------
if __name__ == "__main__":
    app.run(debug=True)
