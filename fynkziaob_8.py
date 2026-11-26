# Задание 8 (Напишите make_adder(value), возвращающую функцию прибавления value к переданному числу. Проверьте на числах 5 и 7.)
def make_adder(value):
    def adder(number):
        return number + value
    return adder

five = make_adder(5)
seven = make_adder(7)
print(five(10))
print(seven(10))
