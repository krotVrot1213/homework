#дан список целых чисел.Подсчитать сколько четных чисел в списке

list_number = [7, 14, 3, 48, 66, 51, 654]
i = 0
number_counter = 0

while i < len(list_number):
   if list_number[i] % 2 == 0:
      number_counter += 1
   i += 1
print(number_counter)
