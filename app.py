from flask import Flask, jsonify, request

app = Flask(__name__)

existing_models = ["Model S", "Model 3", "Model X", "Model Y"]

products = [
    {"id": 1, "name": "Laptop", "price": 899.99, "category": "electronics"},
    {"id": 2, "name": "Book", "price": 14.99, "category": "books"},
    {"id": 3, "name": "Desk", "price": 199.99, "category": "furniture"},
]

# Welcome visitors to Flatiron Cars.
@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Welcome to Flatiron Cars!"})

# Look up a model name in the Flatiron Cars fleet.
@app.route("/<model>", methods=["GET"])
def get_model(model):
    if model in existing_models:
        return jsonify({"message": f"Flatiron {model} is in our fleet!"})
    return jsonify({"message": f"No models called {model} exists in our catalog."})

# List all products, optionally filtering by the category query parameter.
@app.route("/products", methods=["GET"])
def get_products():
    category = request.args.get("category")
    if category:
        filtered_products = [
            product
            for product in products
            if product["category"].lower() == category.lower()
        ]
        return jsonify(filtered_products)
    return jsonify(products)

# Return one product by ID, or a JSON 404 response when it does not exist.
@app.route("/products/<int:id>", methods=["GET"])
def get_product_by_id(id):
    product = next((product for product in products if product["id"] == id), None)
    if product is None:
        return jsonify({"error": "Product not found"}), 404
    return jsonify(product)

if __name__ == "__main__":
    app.run(debug=True)
