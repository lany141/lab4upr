from money import Money

class BaseDiscountStrategy:
    def apply(self, price: Money):
        return price

class RegularStrategy(BaseDiscountStrategy):
    pass

class PrivilegedStrategy(BaseDiscountStrategy):
    def __init__(self, percent: float):
        percent = float(percent)
        if percent < 0 or percent > 100:
            raise ValueError("Скидка должна быть от 0 до 100%")
        self.percent = percent

    def apply(self, price: Money):
        k = 1 - self.percent / 100.0
        return Money(price.amount * k, price.currency)
