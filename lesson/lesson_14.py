# завдання 1


# colors = ["black", "yellow", "blue"]

# for color in colors:
#     print(color)
#
# for color in colors:
#     if color[0] == "b":
#         print(color)
#
# for color in colors:
#     if len(color) > 5:
#         print(color)

# colors.append("red")
# colors.append("green")
# colors.append("purple")

# for color in colors:
#     print(color.upper())
#
# if "blue" in colors:
#     colors.remove("blue")
#     print(colors)
#
# colors.sort()
# print(colors)
#
# for color in range(len(colors)):
#      print(f"{color + 1}.{colors[color]}")


#  Завдання 2


# words = input("Введіть слова через пробіл:").split()
#
# new_words = [f"**{word}**" for word in words]
#
# print(new_words)

# Завдання 3

# products = ["хліб", "молоко", "сир", "яблука", "кава"]
# prices = [20.5, 28.0, 120.0, 45.3, 89.9]
#
# product = input("Введіть назву товару: ")
#
# if product in products:
#     ind = products.index(product)
#     price = prices[ind]
#     print(f"Ціна товару {product}: {price} грн")
# else:
#     print("Такого товару немає в списку.")

# Завдання 4

# products = ["хліб", "молоко", "сир", "яблука", "кава"]
# prices = [20.5, 28.0, 120.0, 45.3, 89.9]
# count = []
#
# print("1 - додати товар до кошика:")
# print("2 - видалити товар з кошика:")
# print("3 - вивести загальну ціну:")
# print("4 - очистити кошик:")
# print("5 - добавити новий товар у магазин:")
# print("6 - вихід:")
#
# while True:
#     num = int(input("Виберіть пункт меню:"))
#
#     if num == 6:
#         print("До побачення!")
#         break
#
#     if num == 4:
#         count = []
#         print("Кошик порожній")
#
#     if num == 1:
#         product = input("Введіть товар:")
#         if product in products:
#             count.append(product)
#         else:
#             print("Такого товару немає")
#
#     if num == 2:
#         product = input("Введіть товар:")
#         if product in count:
#             count.remove(product)
#         else:
#             print("Такого товару немає в кошику")
#
#     if num == 5:
#         new_product = input("Введіть новий товар:")
#         products.append(new_product)
#         new_price = float(input("Введіть ціну нового товару:"))
#         prices.append(new_price)
#
#     if num == 3:
#
#         total = 0
#
#         for product in count:
#             ind = products.index(product)
#             price = prices[ind]
#
#             total += price
#
#         print(f"Загальна ціна кошика: {total}")


# З пунктом 3 виникла проблема, якщо не важко, поясніть будь ласка
# як вивести загальну ціну. Дуже дякую.

# Завдання 5

# import random
#
# STAT_NAMES = ["Strength", "Wisdom", "Intelligence", "Charisma", "Dexterity"]
#
# stats = [0] * len(STAT_NAMES)
#
# chosen_stat = input("\nОберіть характеристику для покращення: ")
#
# bonus = random.randint(5, 10)
#
# if chosen_stat in STAT_NAMES:
#     ind = STAT_NAMES.index(chosen_stat)
#     stats[ind] += bonus
#
# print(f"{chosen_stat} підвищено на {bonus} поінтів")
#
# for i in range(len(STAT_NAMES)):
#     print(f"{STAT_NAMES[i]} - {stats[i]}")

# Завдання 6

# import random
#
# STAT_NAMES = ["Strength", "Wisdom", "Intelligence", "Charisma", "Dexterity"]
#
# stats = [0] * len(STAT_NAMES)
#
# bonus = random.randint(20, 30)
#
# fireball = [12, 15, 28, 10, 5]
# lightning = [7, 13, 15, 30, 10]
# silence = [23, 10, 12, 7, 18]
#
# print("Меню гравця:")
# print("1 - Подивитись стати:")
# print("2 - Збільшити значення стату:")
# print("3 - Переглянути список скілів:")
# print("4 - Переглянути кількість потрібних статів для певного скіла:")
# print("5 - Застосувати скіл:")
# print()
#
# while True:
#     choice = int(input("Виберіть пункт меню:"))
#     print()
#     if choice == 1:
#         for i in range(len(STAT_NAMES)):
#             print(f"{STAT_NAMES[i]} - {stats[i]}")
#
#     elif choice == 2:
#         chosen_stat = input("\nОберіть характеристику для покращення: ")
#         if chosen_stat in STAT_NAMES:
#              ind = STAT_NAMES.index(chosen_stat)
#              bonus = random.randint(20, 30)
#              stats[ind] += bonus
#              print(f"{chosen_stat} підвищено на {bonus} поінтів")
#
#     elif choice == 3:
#         print("Доступні скіли:")
#         for skill in ("fireball", "lightning","silence"):
#             print(skill)
#
#     elif choice == 4:
#         skil = input("З яким скілом бажаєте ознайомитись?:")
#         if skil == "fireball":
#             print("Необхідні стати:")
#             for i in range(len(STAT_NAMES)):
#                 print(f"{STAT_NAMES[i]} - {fireball[i]}")
#
#         if skil == "lightning":
#             print("Необхідні стати:")
#             for i in range(len(STAT_NAMES)):
#                 print(f"{STAT_NAMES[i]} - {lightning[i]}")
#
#         if skil == "silence":
#             print("Необхідні стати:")
#             for i in range(len(STAT_NAMES)):
#                 print(f"{STAT_NAMES[i]} - {silence[i]}")
#
#     elif choice == 5:
#         use_skil = input("Який скіл застосувати?")
#         if use_skil == "fireball":
#             for i in range(len(fireball)):
#                 if stats[i] < fireball[i]:
#                     print("Не достатньо скілів!")
#                     break
#             else:
#                 print("FIREBALL !!!")
#
#         if use_skil == "lightning":
#             for i in range(len(lightning)):
#                 if stats[i] < lightning[i]:
#                     print("Не достатньо скілів!")
#                     break
#             else:
#                 print("LIGHTNING !!!")
#
#         if use_skil == "silence":
#             for i in range(len(silence)):
#                 if stats[i] < silence[i]:
#                     print("Не достатньо скілів!")
#                     break
#             else:
#                 print("SILENCE !!!")
#
#     else:
#         print("Виберіть правильний пункт меню!")
#         continue
