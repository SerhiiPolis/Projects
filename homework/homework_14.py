# Завдання 1


# words = input("Введіть слова через пробіл").split()
# num = int(input("Введіть число"))
# words.sort()
#
# print(f"{words[:num]}")

# Завдання 2

# words = input("Введіть слова через пробіл: ").split()
#
# emails = []
#
# for word in words:
#     email = word + "@gmail.com"
#     emails.append(email)
#
# for email in emails:
#     print(email)

# Завдання 3

# versions = ["негативно", "скоріше негативно", "нейтрально", "скоріше позитивно", "позитивно"]
# answers = [0] * len(versions)
#
# while True:
#     choice = input("Ваша відповідь:")
#
#     if choice == "END":
#         for i in range(len(versions)):
#             print(f"{versions[i]} - {answers[i]}")
#         print("До побачення!")
#         break
#
#     if choice in versions:
#         ind = versions.index(choice)
#         answers[ind] += 1
