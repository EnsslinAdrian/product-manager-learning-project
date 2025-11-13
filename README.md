# ProductSync -- Mini Online‑Shop Backend (Python)

ProductSync is a small, educational backend system written in Python.\
It demonstrates API integration, OOP, SQLite database management,
logging,\
data export, and modular architecture --- all implemented without
frameworks.

------------------------------------------------------------------------

## ⭐ Features

### 🔹 API Integration

Fetch product data from the FakeStoreAPI:
https://fakestoreapi.com/products

### 🔹 SQLite Database

Products are stored locally with full CRUD: - Create product - Read all
products - Update price - Delete product - Search by title

### 🔹 Object-Oriented Design

A `Product` class encapsulates product fields and database insertion
logic.

### 🔹 Logging

All system messages and errors are logged to `logs/logs.log`.

### 🔹 Data Export

Export all products to: - `backups/products.json` -
`backups/products.csv`

### 🔹 CLI Interface

Simple menu-driven interface for interacting with the system.

------------------------------------------------------------------------

## 📁 Project Structure

    /classes
        product_class.py
    /tests
        test_api.py (optional)
        test_database.py (optional)
    /logs
    /backups
    main_shop.py
    config.py
    article_request.py
    database.py
    exports.py
    .env
    .gitignore

------------------------------------------------------------------------

## 🛠 Installation

### 1. Clone the repository

``` bash
git clone https://github.com/<yourname>/productsync.git
cd productsync
```

### 2. Create virtual environment

``` bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scriptsctivate     # Windows
```

### 3. Install required packages

    pip install -r requirements.txt

------------------------------------------------------------------------

## ⚙️ Environment Variables

The project uses a `.env` file.\
Example:

    URL_ARTICLE=https://fakestoreapi.com/products
    DB_NAME=shop.db

------------------------------------------------------------------------

## ▶️ Run the App

``` bash
python main_shop.py
```

------------------------------------------------------------------------

## 🧪 Optional: Running Tests

If you add unit tests:

``` bash
python -m unittest discover -s tests
```

------------------------------------------------------------------------

## 📦 Exports

JSON:

    backups/products.json

CSV:

    backups/products.csv

------------------------------------------------------------------------

## 📝 License

This project is created for learning purposes and is free to use.
