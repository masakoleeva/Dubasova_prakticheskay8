# Задание 6 (Напишите transform(values, action), которая возвращает список результатов применения функции прибавления 10 к числам [1, 2, 3].)
def transform(values, action):
    result = []
    for z in values:
        result.append(action(z))
    return result

def ten(x):
    return x + 10

print(transform([1, 2, 3], ten))
