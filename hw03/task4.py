#даны два числа.найти среднее арифметическое и геометрическое этих чисел

num1 = float(input("number1 : "))
num2 = float(input("number2 : "))

arith_number = (num1 + num2) / 2
geom_number = (num1 * num2) ** 0.5
print(f"{arith_number:}")
print(f"{geom_number:}")