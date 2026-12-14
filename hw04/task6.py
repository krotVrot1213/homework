# введите число. Если это число делтсся на 1000 без остатка то
# вывидите его на экран 'millennium'.


enter_a_number = input()
if enter_a_number.isnumeric():
	int_enter_a_number = int(enter_a_number)
	if int_enter_a_number % 1000 == 0:
		print('millennium')
	else:
		print('not millennium')
else:
	print('not number!')

