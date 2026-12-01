class Product:
    def __init__(self, id, name, price):

        if price < 0:
            raise ValueError("Цена не может быть отрицательной")
        
        self.id = id
        self.name = name
        self.price = price