from atc import ATC
from errors import TariffError

# Список городов (можешь подправить под свой набор)
CITIES = ["Москва", "Санкт-Петербург", "Казань", "Новосибирск", "Екатеринбург"]

def print_menu():
    print("\n=== МЕНЮ АТС ===")
    print("1. Добавить или изменить тариф для города")
    print("2. Показать тарифы")
    print("3. Показать среднюю стоимость всех тарифов")
    print("4. Показать общую сумму всех тарифов")
    print("5. Изменить все цены на %")
    print("0. Выход")

def read_int(prompt: str) -> int:
    while True:
        s = input(prompt).strip()
        try:
            return int(s)
        except ValueError:
            print("Ошибка: нужно ввести целое число.")

def read_int_in_range(prompt: str, min_v: int, max_v: int) -> int:
    while True:
        v = read_int(prompt)
        if min_v <= v <= max_v:
            return v
        print(f"Ошибка: число должно быть от {min_v} до {max_v}.")

def read_float_in_range(prompt: str, min_v: float, max_v: float) -> float:
    while True:
        s = input(prompt).strip().replace(",", ".")
        try:
            val = float(s)
            if min_v <= val <= max_v:
                return val
            print(f"Ошибка: число должно быть от {min_v:.2f} до {max_v:.2f}.")
        except ValueError:
            print("Ошибка: нужно ввести число (например 2.50).")

def read_city_by_number() -> str:
    print("Выберите город:")
    for i, name in enumerate(CITIES, start=1):
        print(f"{i}. {name}")
    n = read_int_in_range("Номер: ", 1, len(CITIES))
    return CITIES[n - 1]

def add_or_update_tariff_flow(system: ATC):
    city = read_city_by_number()
    price = read_float_in_range("Введите цену за минуту (руб): ", 0.01, 1000.00)
    print("Тип тарифа: 1) Обычный   2) Льготный")
    t = read_int_in_range("> ", 1, 2)
    is_priv = (t == 2)
    disc = 0.0
    if is_priv:
        disc = read_float_in_range("Скидка, % (0..100): ", 0.0, 100.0)

    system.set_or_add_tariff(name=city, price=price, is_privileged=is_priv, discount_percent=disc)
    msg_disc = f", скидка {disc:.0f}%" if is_priv else ""
    print(f"Тариф сохранён: {city} = {price:.2f} руб/мин{msg_disc}")

def list_tariffs_flow(system: ATC):
    items = system.list_tariffs()
    print("Тарифы:")
    if not items:
        print("(пусто)")
        return
    for t in items:
        print(f" - {t.name}: {t.final_price()}")

def average_flow(system: ATC):
    try:
        avg = system.average_price()
        print(f"Средняя стоимость всех тарифов: {avg}")
    except TariffError as e:
        print("Ошибка:", e)

def sum_all_tariffs_flow(system: ATC):
    try:
        total = system.total_final_price()
        print(f"Общая сумма всех тарифов: {total}")
    except TariffError as e:
        print("Ошибка:", e)

def increase_all_tariffs_flow(system: ATC):
    percent = read_float_in_range(
        "На сколько процентов изменить цены (можно -100..500, например -10 для снижения): ",
        -100.0, 500.0
    )
    try:
        system.increase_all_prices(percent)
        print(f"Готово: цены изменены на {percent:.2f}%")
    except (ValueError, TariffError) as e:
        print("Ошибка:", e)

def main():
    system = ATC()

    try:
        import tariffs
        tariffs.seed_defaults(system)
    except Exception:
        pass

    while True:
        print_menu()
        choice = read_int("Выберите пункт меню: ")
        try:
            if choice == 1:
                add_or_update_tariff_flow(system)
            elif choice == 2:
                list_tariffs_flow(system)
            elif choice == 3:
                average_flow(system)
            elif choice == 4:
                sum_all_tariffs_flow(system)
            elif choice == 5:
                increase_all_tariffs_flow(system)
            elif choice == 0:
                print("Выход...")
                break
            else:
                print("Нет такого пункта меню!")
        except (ValueError, TariffError) as e:
            print("Ошибка:", e)

if __name__ == "__main__":
    main()
