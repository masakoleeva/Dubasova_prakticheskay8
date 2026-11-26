# Задание 9 (Напишите make_counter(), возвращающую функцию-счётчик. Каждый её вызов должен возвращать следующее число, начиная с 1.)
def make_counter():
    count = 0
    def number():
        nonlocal count
        count += 1
        return count
    return number

go = make_counter()
print(go()) 
print(go()) 
print(go()) 
