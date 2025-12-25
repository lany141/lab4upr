from money import Money
from errors import TariffError
from strategy import BaseDiscountStrategy, RegularStrategy, PrivilegedStrategy

class BaseComponent:
    def __init__(self):
        self.ready = True

class LoggerMixin(BaseComponent):
    def __init__(self):
        super().__init__()
        self._logs = []

    def log(self, msg: str):
        self._logs.append(msg)

class ValidatorMixin(BaseComponent):
    def __init__(self):
        super().__init__()

    def _ensure_money(self, m):
        if not isinstance(m, Money):
            raise TariffError("Цена должна быть типом Money")

class Tariff:
    def __init__(self, name: str, base_price: Money, strategy: BaseDiscountStrategy):
        self.name = name.strip()
        self.base_price = base_price
        self.strategy = strategy

    def final_price(self):
        return self.strategy.apply(self.base_price)

    def __repr__(self):
        return f"Tariff('{self.name}', {self.final_price()})"

class ATC(LoggerMixin, ValidatorMixin):
    def __init__(self):
        super().__init__()
        self._tariffs = []

    def add_tariff(self, name: str, price: Money, strategy=None):
        self._ensure_money(price)
        if not name or not name.strip():
            raise TariffError("Пустое имя тарифа")
        strategy = strategy or RegularStrategy()
        t = Tariff(name.strip(), price, strategy)
        self._tariffs.append(t)
        self.log(f"Добавлен тариф: {t}")

    def set_or_add_tariff(self, name: str, price: float, is_privileged: bool,
                          discount_percent: float | None = None, currency: str = "RUB"):
        new_price = Money(price, currency)
        strategy = PrivilegedStrategy(discount_percent or 0.0) if is_privileged else RegularStrategy()

        found = None
        for t in self._tariffs:
            if t.name.lower() == name.strip().lower():
                found = t
                break

        if found is not None:
            found.base_price = new_price
            found.strategy = strategy
            self.log(f"Обновлён тариф: {found}")
        else:
            self.add_tariff(name=name, price=new_price, strategy=strategy)

    def list_tariffs(self):
        return list(self._tariffs)

    def average_price(self) -> Money:
        if not self._tariffs:
            raise TariffError("Нет тарифов")
        first = self._tariffs[0].final_price()
        currency = first.currency
        total = Money(0, currency)
        for t in self._tariffs:
            fp = t.final_price()
            if fp.currency != currency:
                raise TariffError("Разные валюты тарифов")
            total = total + fp
        return Money(total.amount / len(self._tariffs), currency)

    def total_final_price(self):
        if not self._tariffs:
            raise TariffError("Нет тарифов")
        first = self._tariffs[0].final_price()
        currency = first.currency
        total = Money(0, currency)
        for t in self._tariffs:
            fp = t.final_price()
            if fp.currency != currency:
                raise TariffError("Разные валюты тарифов")
            total = total + fp
        return total

    def increase_all_prices(self, percent: float):
        factor = 1 + float(percent) / 100.0
        if factor < 0:
            raise ValueError("Итоговый коэффициент не может быть отрицательным")
        for t in self._tariffs:
            t.base_price = t.base_price * factor
        self.log(f"Массовое изменение цен: {percent:.2f}%")
