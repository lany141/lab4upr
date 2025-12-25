from money import Money
from strategy import RegularStrategy, PrivilegedStrategy

def seed_defaults(atc):
    atc.add_tariff("Базовый",  Money(1.50, "RUB"), RegularStrategy())
    atc.add_tariff("Льготный", Money(1.50, "RUB"), PrivilegedStrategy(20))
