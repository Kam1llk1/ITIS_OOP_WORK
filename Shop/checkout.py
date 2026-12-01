class Checkout:
    def __init__(self, cart, formatter, discount=None): #в мейне будем передавать все, поэтому тут не импортируй
        self.cart = cart
        self.formatter = formatter
        self.discount = discount

    def full_sum(self):
        subtotal = self.cart.total_sum()
        #discount к субтотолу примени и выведи короче получившийся

    def print_receipt(self):
        if len(self.cart.items) == 0:
            print("Корзина пуста")
            return

        print("========== ЧЕК ==========")
        #for product, quantity in self.cart.items.items():
        #    line_sum = product.price * quantity
        #    print(f"{product.name} x{quantity} — {сдесь ты свое форматер}") сам доделай 

        totalsum = self.cart.total_sum()
        total = self.full_sum()
        discount_sum = totalsum - total

        print("-------------------------")
        # print(f"Сумма без скидки: {форматер к тотал суму}") доделай

        # if self.discount is not None:
        #     print(f"")
        #
        # print(f"ИТОГО: {тож по форматеру ток к тотолу уже}")
        # print("=========================\n") доделай