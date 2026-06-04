class Product:
    def __init__(self, article, name, year, budget, category):
        self.article = article
        self.name = name
        self.year = year
        self.budget = budget
        self.category = category
    def __repr__(self):
        return f"Product({self.article}, {self.name}, {self.year}, {self.budget}, {self.category})"
