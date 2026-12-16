# даны катеты прямоуго-го трехугольника.Найти его гипотенузу и площадь

import math

a = float(input("1 катет: "))
b = float(input("2 катет: "))

c = math.sqrt(a**2 + b**2)
area = 0.5 * a * b

print(f"Гипотенуза: {c}")
print(f"Площадь: {area}")
