import random

# Генерация случайного числа от 1 до 100
secret_number = random.randint(1, 100)

print("Я загадал число от 1 до 100. Попробуйте угадать!")

while True:
    # Ввод числа пользователем
    guess = int(input("Введите ваше число: "))

    # Проверка догадки
    if guess > secret_number:
        print("Слишком много, попробуйте еще раз")
    elif guess < secret_number:
        print("Слишком мало, попробуйте еще раз")
    else:
        print("Вы угадали, поздравляем!")
        break
