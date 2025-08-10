#Task 1
# names = ["Александр", "Алекс", "Альберт"]
# surnames = ["Вотяк", "Вотяков", "Вотякович"]
# lastname = "Романович"

# for i in names:
#     for j in surnames:
#         print(f"Диплом с отличием вручается {j}у {i}у {lastname}у")

#Task 2
# number_1 = input()
# number_2 = int(input())
# number_3 = int(input())
# print(f"{number_1}{number_2:04}-{number_3:03}")

#Task 3
# A = int(input("Введите число А: "))
# B = int(input("Введите число B: "))

# print(f"{A:>10}")
# print(f"{B:>10}")
# print(f"{A+B:>10}")

#Task 4

# money = 100_000_000
# r = int(input("Введите процент, под который были положены деньги: "))
# k = int(input("Введите количество месяцев, в течение которых деньги лежали в банке: "))
# for i in range(k):
#     money *= (1+r*0.01)
# print(f"{money:,.2f}")

# Task 5

# for x in range(1, 11):
#     for y in range(1, 11):
#         if (x * y) % 10 == 0:
#             print(f"[DEBUG] a={x} b={y} result={x*y}")

#Task 6
def fake_ip(a, b, c, d):
    formats = {
        "Восьмибитное двоичное": ("{:08b}."*4)[:-1],
        "Двоичное": ("{:b}."*4)[:-1],
        "Восьмиричное": ("{:o}."*4)[:-1],
        "Десятичное": ("{}."*4)[:-1],
        "Шестнадцатиричное": ("{:X}."*4)[:-1],
    }
    for name, ad in formats.items():
        print(f"• {name}: {ad.format(a,b,c,d)}")



a = int(input())
b = int(input())
c = int(input())
d = int(input())
fake_ip(a,b,c,d)

