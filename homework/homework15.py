import random

words = [
    "кавун",
    "слива",
    "лимон",
    "книга",
    "ручка",
    "екран",
]

secret_word = random.choice(words)
hidden_word = ["_"] * len(secret_word)

while True:
    choise = input("Введіть слово з 5 літер:").lower()
    if choise == "END":
        print("Гру закінчено!")
        print(f"Секретне слово - {secret_word} ")
        break

    if not choise.isalpha():
        print("В слові є цифри!")
        continue

    if len(choise) != 5:
        print("Має бути слово з 5 літер")
        continue

    for i in range(len(choise)):
        if choise[i] == secret_word[i]:
            hidden_word[i] = choise[i]
        if choise[i] in secret_word and choise[i] != secret_word[i]:
            print(f"Буква {choise[i].upper()} є в слові, але не на свому місці !")

    print(hidden_word)

    if "_" not in hidden_word:
        print("ПЕРЕМОГА !!!")
        print()
        print(f"Ти вгадав слово - {secret_word}")
        break
