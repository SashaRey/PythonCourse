#Задача 1
# R = [45, 84, 10, 58]
# A = R
# R[0] = 54
# print(A[0] + R[0])
# Поскольку A и R ссылаются на один и тот же объект, то первый элемент в обоих списках будет 54
# Ответ - 108

#Задача 2
# import copy
# arr = []

# for i in range(1,6):
#     arr.append(int(input(f"Введите {i}-е число: ")))
# arr_1 = arr[:]
# arr_2 = arr.copy()
# arr_3 = copy.copy(arr)
# arr_4 = copy.deepcopy(arr)
# arr_5 = list(arr)
# print(5, sum(arr))

# Задача 3
# AR = [[90, 99, 109, 119]] * 4
# print(AR)
# AR[0][0], AR[3][3] = 890, 76
# print(AR)
# print(AR[1][0] + AR[2][3])
#Ответ - 966, потому что изменились все вложенные списки


#Задача 4
# import sys
# animals = ["cat", "cat", "dog", "bird", "capybara", "capybara", "capybara"]
# a = dict()
# animal_ref_count = 0
# for i in animals:
#     if i not in a:
#         a[i] = animals.count(i)

# for animal in a:
#     animal_ref_count += sys.getrefcount(animal)
# print(animal_ref_count, sys.getrefcount(1)+sys.getrefcount(2)+sys.getrefcount(3))


#Задача 5
# def count_pairs(arr):
#     identical_pairs = equal_pairs = 0
#     l = len(arr)
#     for i in range(l-1):
#         for j in range(i+1, l):
#             if arr[i] is arr[j]:
#                 identical_pairs += 1
#             if arr[i] == arr[j]:
#                 equal_pairs += 1
#     return print(identical_pairs, equal_pairs)



# backpack = ["capybara", "capyraba", "capyba", "capyba", "capybara",
# 2999, 2999, "capybara", [7, 7, 7], [7, 7, 7], [7, 7, 7],
# [7, 7, 7]] + [[8, 8]] * 5



# count_pairs(backpack)

#Задача 6
recursive_salad = ["lettuce", "chicken", "cheese", "sauce", "tomatoes", "croutons"]
recursive_salad.append(recursive_salad + ["salt", "pepper"])
#Ответ: tomatoes и pepper, т.к. на втором обращении под 4 индексом также будут томаты, а на 127 в конце будет перец, тк он содержится в списке на последнем индексе, начиная с последнего обращения 