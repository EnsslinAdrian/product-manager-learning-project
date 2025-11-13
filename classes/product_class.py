from database import create_article

class Product():
    def __init__(self, title: str, price: float, category: str, description: str):
        self.title = title
        self.price = price
        self.category = category
        self.desciption = description

    def save_database(self):
        create_article(self.title, self.price, self.category, self.desciption)

    def __str__(self):
        return f'{self.title} ({self.category})'