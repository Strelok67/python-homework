# ==========================================
# Практическая работа №5. Циклы for и while
# ==========================================

print("========== ЗАДАНИЯ: ЦИКЛ FOR ==========\n")

# 1. Выведите все числа от 1 до 10.
print("--- for 1 ---")
for i in range(1, 11):
    print(i, end=" ")
print()

# 2. Выведите все чётные числа от 2 до 50.
print("\n--- for 2 ---")
for i in range(2, 51, 2):
    print(i, end=" ")
print()

# 3. Выведите числа от 10 до 1 в порядке убывания.
print("\n--- for 3 ---")
for i in range(10, 0, -1):
    print(i, end=" ")
print()

# 4. Дано число n. Найдите сумму всех чисел от 1 до n.
print("\n--- for 4 ---")
n = int(input("Введите n для суммы: "))
total = sum(range(1, n + 1))
print("Сумма:", total)

# 5. Дано число n. Найдите его факториал.
print("\n--- for 5 ---")
n = int(input("Введите n для факториала: "))
fact = 1
for i in range(1, n + 1):
    fact *= i
print("Факториал:", fact)

# 6. Дано число n. Выведите таблицу умножения на n от 1 до 10.
print("\n--- for 6 ---")
n = int(input("Введите n для таблицы умножения: "))
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")

# 7. Дан список чисел. Посчитайте, сколько в нём положительных чисел.
print("\n--- for 7 ---")
numbers = [5, -3, 8, 0, -1, 12, 7, -4]
pos_count = 0
for x in numbers:
    if x > 0:
        pos_count += 1
print("Список:", numbers)
print("Положительных чисел:", pos_count)

# 8. Дана строка. Посчитайте, сколько в ней гласных букв.
print("\n--- for 8 ---")
text = "Привет, мир! Программирование на Python."
vowels = "аеёиоуыэюяАЕЁИОУЫЭЮЯ"
vowel_count = 0
for ch in text:
    if ch in vowels:
        vowel_count += 1
print("Строка:", text)
print("Гласных букв:", vowel_count)

# 9. Дан список чисел. Найдите наибольший элемент, не используя max().
print("\n--- for 9 ---")
numbers = [12, 45, 7, 89, 23, 56]
max_elem = numbers[0]
for x in numbers[1:]:
    if x > max_elem:
        max_elem = x
print("Список:", numbers)
print("Наибольший элемент:", max_elem)

# 10. Выведите таблицу умножения от 1 до 9 в виде квадрата.
print("\n--- for 10 ---")
for i in range(1, 10):
    for j in range(1, 10):
        print(f"{i * j:3}", end=" ")
    print()


print("\n\n========== ЗАДАНИЯ: ЦИКЛ WHILE ==========\n")

# 1. Выведите все числа от 1 до 10 с помощью while.
print("--- while 1 ---")
i = 1
while i <= 10:
    print(i, end=" ")
    i += 1
print()

# 2. Вводите числа, пока не будет введён 0. Выведите сумму введённых чисел.
print("\n--- while 2 ---")
total = 0
while True:
    num = int(input("Введите число (0 для выхода): "))
    if num == 0:
        break
    total += num
print("Сумма введённых чисел:", total)

# 3. Дано натуральное число. Посчитайте количество его цифр.
print("\n--- while 3 ---")
n = int(input("Введите натуральное число для подсчета цифр: "))
count = 0
temp = abs(n)
while temp > 0:
    count += 1
    temp //= 10
print("Количество цифр:", count)

# 4. Дано натуральное число. Найдите сумму его цифр.
print("\n--- while 4 ---")
n = int(input("Введите натуральное число для суммы цифр: "))
digit_sum = 0
temp = abs(n)
while temp > 0:
    digit_sum += temp % 10
    temp //= 10
print("Сумма цифр:", digit_sum)

# 5. Дано натуральное число. Выведите его цифры в обратном порядке одним числом.
print("\n--- while 5 ---")
n = int(input("Введите натуральное число для переворота: "))
reversed_num = 0
temp = abs(n)
while temp > 0:
    reversed_num = reversed_num * 10 + temp % 10
    temp //= 10
print("Число в обратном порядке:", reversed_num)

# 6. Дано число n. Выведите все степени двойки, не превышающие n.
print("\n--- while 6 ---")
n = int(input("Введите число n: "))
power = 1
while power <= n:
    print(power, end=" ")
    power *= 2
print()

# 7. Запрашивайте пароль, пока пользователь не введёт правильный.
print("\n--- while 7 ---")
correct_password = "python123"
while True:
    pwd = input("Введите пароль: ")
    if pwd == correct_password:
        print("Пароль верный!")
        break
    print("Неверный пароль, попробуйте снова.")

# 8. Даны два натуральных числа. Найдите их наибольший общий делитель.
print("\n--- while 8 ---")
a = int(input("Введите первое число: "))
b = int(input("Введите второе число: "))
while b != 0:
    a, b = b, a % b
print("НОД:", a)

# 9. Дано число n. Выведите все числа Фибоначчи, не превышающие n.
print("\n--- while 9 ---")
n = int(input("Введите число n: "))
a, b = 1, 1
print("Числа Фибоначчи:", end=" ")
while a <= n:
    print(a, end=" ")
    a, b = b, a + b
print()

# 10. Программа загадывает число от 1 до 100...
print("\n--- while 10 ---")
import random
secret = random.randint(1, 100)
attempts = 0
while True:
    guess = int(input("Угадайте число от 1 до 100: "))
    attempts += 1
    if guess < secret:
        print("Загаданное число больше.")
    elif guess > secret:
        print("Загаданное число меньше.")
    else:
        print(f"Поздравляю! Вы угадали число {secret} с {attempts} попыток.")
        break