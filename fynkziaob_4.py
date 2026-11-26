# Задание 4 (Напишите функцию run(action), которая вызывает переданную функцию приветствия)
def run(action):
    print("Выполняется")
    action()

def privet():
    print("Приветствие")

run(privet)
