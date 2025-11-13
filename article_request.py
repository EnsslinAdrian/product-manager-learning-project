import requests
from config import URL_ARTICLE
from database import create_article

def get_all_products():
    """
    A method for querying products, also known as fakestoreapi

    return
    all_products list[dict]
    """

    re = requests.get(URL_ARTICLE)
    data = re.json()

    all_products = []
    
    for d in data:
        all_products.append({
            "title": d["title"].strip(),
            "price": d["price"],
            "category": d["category"].strip(),
            "description": d["description"].strip()
        })
    return all_products

def save_all_products():
    """
    It individually transfers all retrieved products to the database to create them.
    """

    all = get_all_products()
    for a in all:
        create_article(a["title"], a["price"], a["category"], a["description"])

