# дан список.создать новый,сдвинутый на 1 элемент в лево
list_1 = [1, 2, 3, 4, 5]
list_2 = []

if len(list_1) > 0:
    list_2 = list_1[1:]
    list_2.append(list_1[0])


print(list_2)