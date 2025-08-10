# G1 = ((lambda x: x ** i) for i in [2,3,4])
# for t in G1:
#     print(t)
#     print(t(10))

# print("______________________________")

# G2 = [(lambda x: x ** i) for i in [2, 3, 4]]
# for t in G2:
#     print(t)
#     print(t(10))

# Задача 1
# D = {'Женя': 89, 'Вася': 100, 'Марк': 71, 'Мария': 79}
# f = list(filter(lambda x: D[x] > 80, D))
# print(f)

# Ответ - ['Женя', 'Вася']. Ну, очевидно почему.
# Программа вернула список, в котором filter оставила те ключи, значение которых >80

# Задача 2
# arr = [2, 4, 6, 8, 10]

# cube = list(map(lambda x: x**3, arr))
# print(cube)

#Задача 3
# arr = [-1, 4, -7, -8, -10, 1, 0]
# finder = list(filter(lambda x: x>0, arr))
# print(finder)

#Задача 4
# from functools import reduce
# numbers = [x for x in range(1, 9)]

# print(reduce(lambda x, y: x*y, numbers))

#Задача 5
# arr = [2, 4, 6, 8, 0, 3, 4, 2, 3, 5, 1, 2]

# max_9 = max(filter(lambda x: x**2 % 9 == 0, arr))
# print(max_9)
matrixs = []
for i in range(int(input("Сколько матриц вводим? "))):
    matrixs.append(f"матрица_{i}")
print(matrixs)