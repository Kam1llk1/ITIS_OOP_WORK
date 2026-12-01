from product import Product

class Cart:
    def __init__(self):
        self.items = {}

    def add(self, product, quantity=1):
        if quantity <= 0:
            print("Количество должно быть больше 0")
            return

        if product in self.items:
            self.items[product] += quantity
        else:
            self.items[product] = quantity

    def remove(self, product, quantity=1):
        if product not in self.items:
            print("Такого товара нет в корзине")
            return

        if quantity >= self.items[product]:
            del self.items[product]
        else:
            self.items[product] -= quantity

    def total_sum(self):
        total = 0
        for product, quantity in self.items.items():
            total += product.price * quantity
        return total