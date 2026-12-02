class Discount:
    # Базовый класс для всех скидок (наследников)
    def apply(self, subtotal):
        return subtotal

    def get_description(self):
        return "Без скидки"


class PercentDiscount(Discount):
    def __init__(self, percent):
        if percent < 0 or percent > 100:
            raise ValueError("Процент скидки должен быть от 0 до 100")
        self.percent = percent

    def apply(self, subtotal):
        return subtotal - (subtotal * self.percent / 100)

    def get_description(self):
        return f"Скидка {self.percent}%"


class FixedDiscount(Discount):
    def __init__(self, amount):
        if amount < 0:
            raise ValueError("Скидка не может быть отрицательной")
        self.amount = amount

    def apply(self, subtotal):
        result = subtotal - self.amount
        if result < 0:
            return 0
        return result

    def get_description(self):
        return f"Фиксированная скидка {self.amount}"


class PromoCodeDiscount(Discount):
    def __init__(self, code, valid_codes):
        self.code = code.upper()
        self.valid_codes = valid_codes

    def apply(self, subtotal):
        if self.code in self.valid_codes:
            discount = self.valid_codes[self.code]
            return discount.apply(subtotal)
        return subtotal

    def get_description(self):
        if self.code in self.valid_codes:
            discount = self.valid_codes[self.code]
            return f"Промокод {self.code} ({discount.get_description()})"
        return f"Промокод {self.code} недействителен"
