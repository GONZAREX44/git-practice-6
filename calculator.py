def add(a: float, b: float) -> float:
    return a + b

def subtract(a: float, b: float) -> float:
    return a - b

def multiply(a: float, b: float) -> float:
    return a * b

def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Деление на ноль невозможно")
    return a / b


def main() -> None:
    operations = {
        "1": ("Сложение", add),
        "2": ("Вычитание", subtract),
        "3": ("Умножение", multiply),
        "4": ("Деление", divide),
    }

    while True:
        print("\n===== КАЛЬКУЛЯТОР =====")
        print("1. Сложение")
        print("2. Вычитание")
        print("3. Умножение")
        print("4. Деление")
        print("5. Выход")

        choice = input("Выберите операцию: ").strip()

        if choice == "5":
            print("Программа завершена.")
            break

        if choice not in operations:
            print("Ошибка: неверный пункт меню.")
            continue

        try:
            a = float(input("Введите первое число: "))
            b = float(input("Введите второе число: "))

            name, operation = operations[choice]
            result = operation(a, b)

            print(f"{name}: {result}")

        except ValueError as error:
            print(f"Ошибка: {error}")

    print("2 + 3 =", add(2, 3))
    print("10 - 4 =", subtract(10, 4))
    print("5 * 6 =", multiply(5, 6))
    print("8 / 2 =", divide(8, 2))


if __name__ == "__main__":
    main()
