# ДЗ ІНДЕКСИ

# Завдання 1

# word = input("Введіть слово:")
# index = int(input("Введіть індекс:"))
#
# if index > len(word):
#     print("Тут немає такого індексу")
# else:
#     new_word = word[:index ] + "*" + word[index + 1:]
#     print(new_word)

# Завдання 2

# word = input("Введіть слово: ")
#
# result = word[0].upper() + word[1:-1] + word[-1].upper()
#
# print(result)

# Завдання 3


# while True:
#     word = input("Введіть слово ( END для виходу):")
#
#     if word == "END":
#         print("До побачення")
#         break
#     elif word[0].lower() == word[-1].lower():
#         print(word)
#
#     else:
#         print("Це щось не те")


# ДЗ СПИСКИ

# my_list = ["хліб", "молоко", "яйця", "сир", "яблука"]
# friend_list = ["молоко", "банани", "яйця", "сік", "печиво"]
#
# general_list = my_list + friend_list
#
# print(f"Усі товари з обох списків - {general_list}")
#
# connected_list = []
#
# for product in general_list:
#     if product not in connected_list:
#         connected_list.append(product)
#
# print(f"Усі товари з обох списків, але без повторень - {connected_list}")
#
# connected_list2 = []
#
# for general_products in my_list:
#     if general_products in friend_list:
#         connected_list2.append(general_products)
#
# print(f"Товари, які є в обох списках - {connected_list2}")
#
# connected_list3 = []
# for product in my_list:
#     if product not in friend_list:
#         connected_list3.append(product)
#
# print(f"Товари, які є у вашому списку, але відсутні у списку друга - {connected_list3}")
