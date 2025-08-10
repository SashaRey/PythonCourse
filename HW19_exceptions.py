import time
import sys

#Task 1

# def calculator(string):
#     expression = [i for i in string.split()]
#     a = expression[0]
#     b = expression[2]
#     sign = expression[1]

#     try:
#         a_int = a.isdigit() or (a.startswith('-') and a[1:].isdigit())
#         b_int = b.isdigit() or (b.startswith('-') and b[1:].isdigit())
        
#         if sign == '/' and a_int and b_int:
#             result = eval(f"{a}//{b}")
#         else:
#             result = eval(f"{a}{sign}{b}")
            
#         return int(result) if isinstance(result, float) and result.is_integer() else result

#     except ZeroDivisionError:
#         return "ERROR"
#     except:
#         return "Invalid input"

# print(calculator(input("Введите выражение: ")))




#Task 2

# def pass_selection():
#     print("Программа ожидает на вход пароли. Если вы желаете получить результат, напишите в консоль stop.\n")
#     data = []
#     possible_pass = []
    

#     while True:
#         p = input().strip()
#         if p.lower() == 'stop':
#             break
#         data.append(p)
    
#     for i in data:
#         try:
#             if all(c in "0123456789abcdef" for c in i):
#                 int(i, 16)
#                 possible_pass.append(i)

#         except ValueError:
#             continue

#     print(possible_pass)

# pass_selection()

#Task 3

'''
Напишите функцию, которая проверяет, есть ли ученик в списке победителей для
каждой из олимпиад, и выведите результат в следующем формате:
# последнее значение в каждой строке выводится при наличии в списке
[название_первой_олимпиады] статус балл_за_олимпиаду
--------------------
[название_второй_олимпиады] статус балл_за_пятую_задачу
--------------------
Если ученик есть в списке победителей, то он получает статус «победитель»,
иначе – статус «призёр», поскольку в этих олимпиадах «вы все уже победители»
'''

# olympiad1 = {"name": "Пробная вышка",
# "winners": {
# "Олеся Олимпиадникова": 594,
# "Олег Олимпиадников": 587,
# "Онисим Олимпиадников": 581,
# }
# }

# olympiad2 = {"name": "Горные воробьи",
# "winners": {
# "Ольга Олимпиадникова": (20, 20, 19, 20),
# "Олеся Олимпиадникова": (19, 19, 20, 20, 17),
# "Офелия Олимпиадникова": (20, 20, 20, 20, 13)
# }
# }


# def check_olympiad(olympiad, student_name):
#     winners = olympiad["winners"]
#     name = olympiad["name"]
#     try:
#         winners = olympiad["winners"]
#         score = winners[f"{student_name}"]
#         status = "победитель"
        
#         if name == "Горные воробьи":
#             try:
#                 score = winners[student_name][4]

#             except IndexError:
#                 score = 0

#     except KeyError:
#         status = "призёр"
#         score = 0
#     finally:
#         print("---------")

#     print(f"{name} {status} {score}")
        


# check_olympiad(olympiad1, "Олеся Олимпиадникова")
# check_olympiad(olympiad2, "Олеся Олимпиадникова")
# check_olympiad(olympiad1, "Ольга Олимпиадникова")
# check_olympiad(olympiad2, "Ольга Олимпиадникова")


# Task 4

# def annoying_program():
#     try:
#         while True:
#             print("Вы не выйдете! Ха-ха-ха! 😈")
#             time.sleep(0.1)
#             annoying_program()  # Рекурсия для усложнения выхода
#     except KeyboardInterrupt:
#         print("Нет, нет, нет! Я не позволю тебе выйти!")
#         annoying_program()  # Игнорируем прерывание и запускаем снова

# if __name__ == "__main__":
#     print("Добро пожаловать в ад! Нажмите Ctrl+C, но это не поможет...")
#     annoying_program()


#Task 5

class TooManyBeersError(Exception):
    pass

class LizardInGlassError(Exception):
    pass

class NegativeBeerError(Exception):
    pass


def process_order(order):
    try:
        if order == "ящерица в стакане":
            raise LizardInGlassError("Такого заказа нет!")
        elif order == "-1 кружку лимонада":
           raise NegativeBeerError("Количество не может быть отрицательным!")
        elif order == "999999999 кружек лимонада":
            raise TooManyBeersError("Столько лимонада нет в баре!")
        elif order == "qwerty кружек лимонада":
            raise ValueError("Некорректный ввод!")
        elif order == "0 кружек лимонада":
            print("Заказ пуст. Ничего не подано.")
        else:
            print(f"Заказ принят: {order}")
        
    except LizardInGlassError as e:
        print(f"Ошибка: {e}")
    except NegativeBeerError as e:
        print(f"Ошибка: {e}")
    except TooManyBeersError as e:
        print(f"Ошибка: {e}")
    except ValueError as e:
        print(f"Ошибка: {e}")
    finally:
        print("Обработка заказа завершена.")

orders = [
    "кружку лимонада",
    "2 кружки лимонада",
    "0 кружек лимонада",
    "999999999 кружек лимонада",
    "ящерица в стакане",
    "–1 кружку лимонада",
    "qwerty кружек лимонада"
]

for order in orders:
    process_order(order)
print("\nРеальный клиент: Где туалет?")
try:
    raise Exception("Бар вспыхивает пламенем!")
except Exception as e:
    print(f"Произошло страшное: {e}")
finally:
    print("Бар сгорел дотла. Конец.")