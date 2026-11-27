
# Module Lab: Building RESTful GET APIs with Flask

## Learning Goals

- Implement RESTful API endpoints using Flask.
- Handle HTTP GET methods to serve resource data.
- Support query parameters and dynamic route segments.
- Return consistent JSON responses using `jsonify()`.
- Follow RESTful conventions in route structure and response formatting.

## Introduction

This project is a **Read-Only RESTful API** for Flatiron Cars and a sample product catalog. It lets users:

- Get a Flatiron Cars welcome message at `/`
- Check whether a car model is in the fleet using `/<model>`
- Retrieve all products via `GET /products`
- Fetch a specific product using `GET /products/<id>`
- Filter products by category using a query string (`/products?category=books`)

The model lookup recognizes `Model S`, `Model 3`, `Model X`, and `Model Y`. Responses are JSON, and unknown product IDs return `404`.

## API Summary

This read-only API returns a welcome message, lists products, filters the list by category, and looks up a product by ID. Successful requests return JSON with status `200`; an unknown product ID returns a JSON error with status `404`.

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `GET` | `/` | Return a welcome message |
| `GET` | `/products` | Return all products |
| `GET` | `/products?category=books` | Filter products by category |
| `GET` | `/products/2` | Return the product with ID `2` |
| `GET` | `/Model%20S` | Check whether Model S is in the fleet |

## Setup Instructions

### Fork and Clone the Repository

1. Go to the provided GitHub repository link.
2. Fork the repository to your GitHub account.
3. Clone the forked repository to your local machine:

```bash
git clone <repo-url>
cd course-8-module-4-get-api-flask
```

### Install Dependencies

Ensure Python is installed:

```bash
python --version
```

Install Flask and dependencies using pipenv:

```bash
pipenv install
pipenv shell
```

Or with pip:

```bash
pip install flask
```

## Tasks

### Task 1: Define the Problem

The app serves car fleet and product catalog information. It should:

- Display `Welcome to Flatiron Cars!` at `/`
- Check a model name against the existing car fleet at `/<model>`
- Serve all products with `GET /products`
- Retrieve individual products via `GET /products/<id>`
- Filter products by category using a query string (e.g. `/products?category=books`)

---

### Task 2: Determine the Design

The Flask API should:

- Use `@app.route()` decorators with `methods=["GET"]`
- Use `request.args.get()` to handle query parameters
- Return all output using `jsonify()`
- Return meaningful HTTP status codes (`200`, `404`)

---

### Task 3: Develop the Code

The Flask routes are implemented in `app.py`. The car route checks the requested model against `existing_models`; product routes provide listing, category filtering, and ID lookup.

---

### Task 4: Test the API

Start the Flask development server:

```bash
python app.py
```

In another terminal, try these requests:

```bash
curl http://localhost:5000/
curl "http://localhost:5000/Model%20S"
curl http://localhost:5000/Cybertruck
curl http://localhost:5000/products
curl http://localhost:5000/products/2
curl "http://localhost:5000/products?category=books"
```

The car routes return these JSON messages:

```json
{"message": "Flatiron Model S is in our fleet!"}
{"message": "No models called Cybertruck exists in our catalog."}
```

The category request returns a JSON array, for example:

```json
[
  {"id": 2, "name": "Book", "price": 14.99, "category": "books"}
]
```

An unknown product ID (for example, `/products/99`) returns status `404` and:

```json
{"error": "Product not found"}
```

---

## Screenshot

![Flatiron Cars model lookup returning a JSON response](flatiron-cars-model-response.png)

## Best Practices

- Use plural nouns for collection routes (e.g., `/products`)
- Use `jsonify()` for all responses
- Return `200 OK` for successful GET requests and `404 Not Found` for an unknown product ID
- Include route comments explaining their purpose

---

## Considerations

**1. Input Validation**
- Handle invalid query parameters or IDs with a clear error message.

**2. Case Sensitivity in Filtering**
- Normalize both category input and stored data to avoid mismatches.

**3. Consistent Response Structure**
- Ensure all responses follow the same JSON format.

**4. Modular Code**
- Keep logic clean and organized. As your API grows, consider separating routes into blueprints and data into separate modules.

---

## Conclusion

After completing this lab, you will:

✅ Understand RESTful GET route structure  
✅ Build routes that serve both collections and single resources  
✅ Use query strings to filter results  
✅ Return structured JSON and meaningful HTTP responses  

This lays the foundation for full CRUD APIs in the next module.
