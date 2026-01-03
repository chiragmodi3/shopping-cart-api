# 🛒 Shopping Cart API

A simple RESTful Shopping Cart API built using Python and Flask.
This API uses in-memory storage (no database).

---

## 🚀 Features
- Add items to cart
- Update item quantity
- View cart items with total price
- Remove item from cart
- Proper HTTP status codes & error handling

---

## 🛠 Tech Stack
- Python
- Flask
- In-memory storage

---

## 📂 Project Setup

### 1️⃣ Install Dependencies
pip install -r requirements.txt

### 2️⃣ Run the Application
python app.py
Server will start at:
http://127.0.0.1:5000

Testing Using Postman
Step 1: Import Collection
Open Postman
Click Import

Select postman_collection.json

Step 2: Available Requests
➕ Add Item

Method: POST
URL: /cart/add
Body (JSON):

{
  "itemId": "1",
  "name": "Laptop",
  "price": 50000,
  "quantity": 1
}

Get Cart

Method: GET
URL: /cart

Delete Item

Method: DELETE
URL: /cart/1