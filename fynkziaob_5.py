# Задание 5 (Напишите apply(action, number), передайте ей функцию удвоения и число 6)
def apply(action, number):
    return action(number)

def double(x):
    return x * 2

print(apply(double, 6))
