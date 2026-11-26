# Задание 7 (Напишите factory(), возвращающую функцию, которая выводит текст «Работает». Вызовите возвращённую функцию.)
def factory():
    def inner():
        print("Работает")
    return inner

saved = factory()
saved()
