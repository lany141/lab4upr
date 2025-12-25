class Money:
    def __init__(self, amount, currency="RUB"):
        amount = float(amount)
        if amount < 0:
            raise ValueError("Сумма не может быть отрицательной")
        self.amount = round(amount, 2)
        self.currency = currency

    def __str__(self):
        return f"{self.amount:.2f} {self.currency}"

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented
        return Money(self.amount + other.amount, self.currency)

    def __mul__(self, factor):
        if not isinstance(factor, (int, float)):
            return NotImplemented
        return Money(self.amount * factor, self.currency)

