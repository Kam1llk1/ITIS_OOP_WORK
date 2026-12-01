from product import Product
from cart import Cart
from checkout import Checkout
#свои сюда закинь

# formatter = к рублю брат только рубль

gpu = Product("RTX 5090", 250000)
mouse = Product("Мышка bloody", 9000)
pad = Product("Коврик", 1000)

cart = Cart()
cart.add(gpu, 1)
cart.add(mouse, 2)
cart.add(pad, 1)
cart.remove(mouse, 1)  # убираем одну мышь

# сдесь скидки создай тип без скидки, фиксированная, процентная
#  потом промокоды после и выводи их