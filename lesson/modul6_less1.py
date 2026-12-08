# Завдання 1


# def phrase():
#     print("“Don't let the noise of others' opinions")
#     print(" drown out your own inner voice.”")
#     print(" " * 20, "Steve Job")
#
# phrase()
# phrase()
# phrase()

# Завдання 2


def calculate_delivery(order_price):
    if order_price >= 1000:
        result = 0
    else:
        result = 80
    return result


# delivery = calculate_delivery(1500)
# print(delivery)

# Завдання 3


def get_positive_number(prompt):
    while True:
        num = int(input(prompt))
        if num < 0:
            print("Число не може бути від'ємним")
            continue
        else:
            return num


# num = get_positive_number("Введіть число: ")
# print("Ваше число:", num)


# Завдання 4

# price = get_positive_number("Введіть вартість замовлення: ")
# delivery = calculate_delivery(price)
# total = price + delivery
#
# print(f"Сума Вашого замовлення -  {total}")

# Завдання 5


# def show_line(num, symbol, is_horizontal):
#     if is_horizontal:
#         print(symbol * num)
#     else:
#         for i in range(num):
#             print(symbol)
#
#
# show_line(9,"|",False)
