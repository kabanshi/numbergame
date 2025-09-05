import random

secret_number = random.randint(1, 100)

while True:
    guess = int(input("Угадайте число от 1 до 100: "))
    if guess == secret_number:
        print("Поздравляю! Вы угадали!")
        break
    elif guess < secret_number:
        print("Меньше")
    else:
        print("Больше")