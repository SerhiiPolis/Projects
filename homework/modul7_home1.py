# Завдання 1


# def phrase ():
#     print("“Don't compare yourself with anyone in this world…")
#     print("if you do so, you are insulting yourself.”")
#     print(" " * 20, "Bill Gates")
#
# phrase()


# Завдання 2

# def squere(lenght:int, is_full:bool, symbol:str="*"):
#     if is_full == True:
#         for side in range(lenght):
#             print(lenght * symbol)
#     else:
#
#
# squere(5,True)
#
# З порожнім квадратом виникли проблеми(((

# Завдання 3

# def show_menu():
#     print("Меню кав'ярні:")
#     print("\tЕспресо – 60 грн")
#     print("\tАмерикано – 75 грн")
#     print("\tКапучино – 90 грн")
#     print("\tЛатте – 100 грн")
#
#
#
# coffee = ["Еспресо", "Американо", "Капучино", "Латте"]
# price = [60, 75, 90, 100]
#
# def order_coffee(name:str, cups:int) -> int:
#
#     for i in range(len(coffee)):
#         if name == coffee[i]:
#             total = price[i] * cups
#             return total
#
# def main():
#     show_menu()
#     print()
#     name = input("Яку каву бажаєте?:")
#     cups = int(input("Скільки чашок?"))
#
#
#     total = order_coffee(name, cups)
#     print(f"Вартість замовлення - {total}")
#
# main()

###
