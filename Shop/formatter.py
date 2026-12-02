class PriceFormatter:
    def __init__(self, currency="₽"):
        self.currency = currency

    def format(self, amount):
        return f"{amount:,.2f} {self.currency}".replace(",", " ")
