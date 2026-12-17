# ==========================================
# Практическая работа №7. Функции в Python
# ==========================================

print("--- Задание 1 ---")
def say_hello():
    print("Привет, мир!")

say_hello()
say_hello()


print("\n--- Задание 2 ---")
def greet(name):
    print(f"Привет, {name}!")

greet("Анна")
greet("Олег")


print("\n--- Задание 3 ---")
def add(a, b):
    return a + b

result = add(3, 5)
print("add(3, 5) =", result)


print("\n--- Задание 4 ---")
def greet_default(name="Гость"):
    print(f"Привет, {name}!")

greet_default("Анна")
greet_default()  # без имени -> Гость


print("\n--- Задание 5 ---")
def subtract(a, b):
    return a - b

print("Позиционные аргументы subtract(10, 4):", subtract(10, 4))
print("Именованные в прямом порядке subtract(a=10, b=4):", subtract(a=10, b=4))
print("Именованные в обратном порядке subtract(b=4, a=10):", subtract(b=4, a=10))


print("\n--- Задание 6 ---")
def introduce(name, city="Москва"):
    return f"Меня зовут {name}, я из {city}"

print(introduce("Анна"))
print(introduce("Анна", "Казань"))


print("\n--- Задание 7 ---")
def multiply(*numbers):
    if not numbers:
        return 1
    result = 1
    for n in numbers:
        result *= n
    return result

print("multiply() =", multiply())
print("multiply(2, 3, 4) =", multiply(2, 3, 4))


print("\n--- Задание 8 ---")
def display_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

display_info(name="Анна", age=20, city="Москва")


print("\n--- Задание 9 ---")
def order(name, quantity=1, *extras):
    extras_str = f", дополнительные позиции: {list(extras)}" if extras else ""
    return f"Товар: {name}, количество: {quantity}{extras_str}"

print(order("Хлеб"))
print(order("Молоко", 2))
print(order("Яблоки", 3, "сок", "сыр"))


print("\n--- Задание 10 ---")
def profile(name, age=18, **kwargs):
    result = [f"Имя: {name}", f"Возраст: {age}"]
    for key, value in kwargs.items():
        result.append(f"{key}: {value}")
    return result

info = profile("Иван", 20, город="Москва", профессия="программист")
for line in info:
    print(line)