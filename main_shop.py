from database import read_all_article, delete_article, search_article, update_article
from classes.product_class import Product
from exports import export_to_json, export_to_csv

def create_new_product():
    """
    Product creation through user input and passing it to the Product class
    """
    title = input(str("Title ")).strip().lower().title()
    price = float(input("Price "))
    category = input(str("Kategorie ")).strip()
    description = input(str("Beschreibung ")).strip()
    Product(title, price, category, description).save_database()

def change_price():
    """
    User input for title and price to change a product
    """
    title = input(str("Title: ")).strip()
    while True:
        price = float(input("Neuer Preis: "))
        if price > 0:
            update_article(price=price, title=title)
            break
        else:
            print("Preis muss größer als 0 sein")

def menu():
    """
    Menu overview for selecting various functions
    """
    print("-- Menu Auswahl --")
    print("1. Alle Produkte anzeigen")
    print("2. Produkt hinzufügen")
    print("3. Produkt löschen")
    print("4. Produkt suchen")
    print("5. Produkt preis ändern")
    print("6. Datenbank exportiern in Json")
    print("7. Datenbank exportieren in CSV")
    print("8. Program Beenden")

def start():
    """
    User input to execute the respective task
    """
    while True:
        value = int(input("Wählen Sie aus "))
        match value:
            case 1: read_all_article()
            case 2: create_new_product()
            case 3: delete_article(input(str("Titel der gelöscht werden soll ")))
            case 4: search_article(input(str("Titel der gesucht werden soll ")))
            case 5: change_price()
            case 6: export_to_json()
            case 7: export_to_csv()
            case 8: 
                print("Programm beended")
                break

menu()
start()
