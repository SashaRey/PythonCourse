# Task №1
# def f(a):
#     return 18 * a * b
#     print(f(1))
# Ошибка - name 'b' is not defined

# Исправленная функция
# def f(a,b):
#     return 18 * a * b
# print(f(1,1))

# Task №2

# for i in range(1,11):
#     summa += i
# print("The sum is: ", summa)
#Ошибка номер 3) Переменная summa не объявлена

# summa = 0
# for i in range(1,11):
#     summa += i
# print("The sum is: ", summa)

#Task №3
# def is_even(n):
#     if n % 2 == 0:
#         print(n, " is even")
#     else:
#         print(n, " is odd")
# is_even('4')
#Ошибка - TypeError

# Исправленный код:

# def is_even(n):
#     if n % 2 == 0:
#         print(n, " is even")
#     else:
#         print(n, " is odd")
# is_even(4)

#Task №4
# def factorial(n):
#     value = 1
#     if n < 0:
#         return None
#     if n == 0:
#         return 1
#     while (n > 0):
#         value *= n
#         n -= 1
#     return print(value)
# factorial(5)

#Task №5
# def is_palindrome(s):
#     s = s.lower()
#     l = len(s)//2
#     for i in range(l):
#         if s[i] != s[-i-1]:
#             return print(False)
#     return print(True)

# is_palindrome("accbcca")

#Task №6
# def multiply(lst):
#     if len(lst) == 0:
#         return None
#     else:
#         result = 1
#         for i in lst:
#             result *= i
#         return result

# multiply([1,2,3,4,5])