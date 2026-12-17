# ==========================================
# Практическая работа №8. Функции как объект
# ==========================================

print("--- Задание 1 ---")
def say_hi():
    print("Привет!")

other = say_hi
other()


print("\n--- Задание 2 ---")
def cube(x):
    return x ** 3

# Два имени для одной функции
cube_alias = cube
print(f"cube(2) = {cube(2)}")
print(f"cube_alias(3) = {cube_alias(3)}")


print("\n--- Задание 3 ---")
def get_five():
    return 5

print("Тип функции get_five:", type(get_five))
print("Тип результата get_five():", type(get_five()))


print("\n--- Задание 4 ---")
def run(action):
    action()

def hello_action():
    print("Приветствие из переданной функции!")

run(hello_action)


print("\n--- Задание 5 ---")
def double(n):
    return n * 2

def apply(action, number):
    return action(number)

print("apply(double, 6) =", apply(double, 6))


print("\n--- Задание 6 ---")
def transform(values, action):
    return [action(v) for v in values]

def add_ten(n):
    return n + 10

print("transform([1, 2, 3], add_ten) =", transform([1, 2, 3], add_ten))


print("\n--- Задание 7 ---")
def factory():
    def worker():
        print("Работает")
    return worker

result_func = factory()
result_func()


print("\n--- Задание 8 ---")
def make_adder(value):
    def adder(n):
        return n + value
    return adder

add_5 = make_adder(5)
add_7 = make_adder(7)
print("5 + 5 =", add_5(5))
print("7 + 7 =", add_7(7))


print("\n--- Задание 9 ---")
def make_counter():
    count = 0
    def counter():
        nonlocal count
        count += 1
        return count
    return counter

counter = make_counter()
print("Счётчик:", counter())
print("Счётчик:", counter())
print("Счётчик:", counter())