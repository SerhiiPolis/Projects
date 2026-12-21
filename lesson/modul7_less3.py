# Завдання 1

# def describe_product(name, price, currency="грн", available=True):
#     print(f"Товар: {name}")
#     print(f"Ціна: {price} {currency}")
#
#     if available:
#         print("Наявність: є в наявності")
#     else:
#         print("Наявність: немає в наявності")
#
# describe_product("ноутбук", 25000)
#
# describe_product(currency = "usd", name = "смартфон", price = 50000, available= True)
#
# describe_product("Лампа", 21.50, currency= "usd", available= False )
#
# describe_product(currency= "usd", name= "Лампа", available= False, price= 21.50)

# Завдання 2

# COFFEE = ["еспресо", "американо", "лате", "капучино"]
# MILK_TYPE = ["звичайне", "кокосове", "мигдальне"]
# SIZE_TYPE = ["маленький", "середній", "великий"]
#
# def order(name:str, size:str, sugar:int, milk:str="Без молока", in_place=False)->None:
#     name.lower()
#     if name not in COFFEE:
#         print("Такого напою немає")
#         return
#
#     if size not in SIZE_TYPE:
#         print("Такого розміру немає")
#         return
#
#     if milk not in MILK_TYPE:
#         print("Такого молока немає")
#         return
#
#     print(f"{name}")
#
#     if sugar == 0:
#         sugar =str("без цукру")
#         print(f"\t{milk} молоко, {sugar}")
#     else:
#         print(f"\t{milk} молоко, {sugar} ложок цукру")
#
#
#     if in_place == False:
#         print("\tЗ собою")
#     else:
#         print("\tУ закладі")
#
# order("еспресо", "великий", 2,"звичайне", True)

# Завдання 3
