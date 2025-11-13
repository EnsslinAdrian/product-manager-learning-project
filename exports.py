from database import get_all_for_export
import json
import csv

def export_to_json():
    """
    Export Database in Backups Json
    """
    data = get_all_for_export()
    with open("backups/products.json", "w", encoding="utf-8") as obf:
        json.dump(data, obf, indent=5)

def export_to_csv():
    """
    Export Database in Backups CSV
    """
    data = get_all_for_export()

    rows = []
    for d in data:
        rows.append([d["ID"], d["title"], d["price"], d["category"], d["description"]])

    with open("backups/products.csv", "w", newline="", encoding="utf-8") as obf:
        writer = csv.writer(obf)
        writer.writerow(["ID", "title", "price", "category", "description"])
        writer.writerows(rows)