from product import Product
from cart import Cart
from checkout import Checkout
from discount import PercentDiscount, FixedDiscount, PromoCodeDiscount
from formatter import PriceFormatter

formatter = PriceFormatter("₽")

# Создание товаров
gpu = Product("RTX 5090", 250000)
mouse = Product("Мышка bloody", 9000)
pad = Product("Коврик", 1000)

# Собираем корзину
cart = Cart()
cart.add(gpu, 1)
cart.add(mouse, 2)
cart.add(pad, 1)
cart.remove(mouse, 1)  # убираем одну мышь

print("1. Без скидки:")
order1 = Checkout(cart, formatter)
order1.print_receipt()

print("2. Процентная скидка:")
order2 = Checkout(cart, formatter, PercentDiscount(15))
order2.print_receipt()

print("3. Фиксированная скидка:")
order3 = Checkout(cart, formatter, FixedDiscount(10000))
order3.print_receipt()

# Промокоды
promos = {
    "SALE20": PercentDiscount(20),
    "WELCOME": FixedDiscount(5000)
}

print("4. Рабочий промокод:")
order4 = Checkout(cart, formatter, PromoCodeDiscount("sale20", promos))
order4.print_receipt()

print("5. Неверный промокод:")
order5 = Checkout(cart, formatter, PromoCodeDiscount("WRONG", promos))
order5.print_receipt()
