import sqlite3
import pprint
from config import DB_NAME, logging

def create_article_table():
    """
    Create Database with tabel
    """
    con = sqlite3.connect(DB_NAME)
    with con:
        try:    
            cursor = con.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS article (
                    ID INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT UNIQUE,
                    price NUMERIC,
                    category TEXT,
                    description TEXT
                );
            """)
            con.commit()

        except Exception as e:
            logging.error(f'Fehler beim erstellen der Datenbank {e}')

def create_article(title: str, price: float, category: str, description: str):
    """
    Create article data in Databes table article

    args
    title: str # The name of Product
    price: float # The price of Product
    category: str # The category of Product
    description: str # The description of product
    """
    con = sqlite3.connect(DB_NAME)
    with con:
        try:
            cursor = con.cursor()
            cursor.execute("""
            INSERT INTO article (title, price, category, description) 
            VALUES (?, ?, ?, ?);""", (title, price, category, description,))

            con.commit()
        except sqlite3.IntegrityError:
            print("❗Artikel exestiert bereits")
        except Exception as e:
            logging.error(f'Fehler beim einfügen {e}')

def delete_article(title: str):
    """
    Delete article in Database with same title

    args
    title: str #The Name of Product
    """
    con = sqlite3.connect(DB_NAME)
    with con:
        try:
            cursor = con.cursor()
            cursor.execute(" DELETE FROM article WHERE title = ?;", (title,))

            if cursor.rowcount == 0:
                print("❗ Artikel existiert nicht.")
            else:
                con.commit()
                print("✅ Artikel erfolgreich gelöscht.")
            
        except Exception as e:
            logging.error("Ein Fehler beim löschen {e}")

def update_article(price: float, title: str):
    """
    Change Price

    args
    price: float #The Price of Product
    title: str # The Title of Product
    """
    con = sqlite3.connect(DB_NAME)
    with con:        
        try:
            cursor = con.cursor()
            cursor.execute("UPDATE article SET price = ? WHERE title = ?; ", (price, title,))

            if cursor.rowcount == 0:
                print("❗ Artikel existiert nicht, wurde nicht geändert.")
            else:
                print("✅ Preis wurde erfolgreich aktualisiert.")

            con.commit()
        except Exception as e:
            logging.error(f'Fehler beim ändern des Preises {e}')

def search_article(title: str):
    """
    Search Product in Database with the same title

    args
    title: str #The name of Product
    """
    con = sqlite3.connect(DB_NAME)
    with con:
        try:
            cursor = con.cursor()
            cursor.execute("SELECT * FROM article WHERE title = ?;", (title,))
            data = cursor.fetchall()
            if data:
                pprint.pprint(data)
            else: 
                print(f'Kein Produkt mit dem Namen {title} gefunden')
        except Exception as e:
            logging.error("Ein Fehler beim suchen {e}")

def read_all_article():
    """
    All articles in the database are read, converted into a dictionary, and output.
    """
    con = sqlite3.connect(DB_NAME)
    con.row_factory = sqlite3.Row
    with con:
        try:   
            cursor = con.cursor()
            cursor.execute("SELECT * FROM article;")

            for r in cursor.fetchall():
                if r:
                    pprint.pprint(dict(r))
                else:
                   print("Noch keine Produkte vorhanden")

        except Exception as e:
            logging.error("Ein fehler beim anzeigen aller Produkte {e}")

def get_all_for_export():
    """
    All articles in the database are read, converted into a dictionary, and output.
    """
    con = sqlite3.connect(DB_NAME)
    con.row_factory = sqlite3.Row
    with con:
        try:   
            cursor = con.cursor()
            cursor.execute("SELECT * FROM article;")

            all_products = []

            for r in cursor.fetchall():
                if r:
                    all_products.append(dict(r))
                else:
                   print("Noch keine Produkte vorhanden")

            return all_products

        except Exception as e:
            logging.error("Ein fehler beim anzeigen aller Produkte {e}")

