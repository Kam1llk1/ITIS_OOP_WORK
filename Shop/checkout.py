class Checkout:
    def __init__(self, cart, formatter, discount=None):
        self.cart = cart
        self.formatter = formatter
        self.discount = discount

    def full_sum(self):
        subtotal = self.cart.total_sum()
        if self.discount is None:
            return subtotal
        return self.discount.apply(subtotal)

    def print_receipt(self):
        if len(self.cart.items) == 0:
            print("Корзина пуста")
            return

        print("========== ЧЕК ==========")
        for product, quantity in self.cart.items.items():
            line_sum = product.price * quantity
            print(f"{product.name} x{quantity} — {self.formatter.format(line_sum)}")


        totalsum = self.cart.total_sum()
        total = self.full_sum()
        discount_sum = totalsum - total

        print("-------------------------")
        print(f"Сумма без скидки: {self.formatter.format(totalsum)}")

        if self.discount is not None:
            print(f"{self.discount.get_description()}: -{self.formatter.format(discount_sum)}")

        print(f"ИТОГО: {self.formatter.format(total)}")
        print("=========================\n")
