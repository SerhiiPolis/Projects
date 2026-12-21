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
    word = input("Введіть слово з 5 літер:").lower()
    if word == "END":
        print("Гру закінчено!")
        print(f"Секретне слово - {secret_word} ")
        break

    if not word.isalpha():
        print("В слові є цифри!")
        continue

    if len(word) != 5:
        print("Має бути слово з 5 літер")
        continue

    for i in range(len(word)):
        if word[i] == secret_word[i]:
            hidden_word[i] = word[i]
        elif word[i] in secret_word:
            print(f"Буква {word[i].upper()} є в слові, але не на свому місці !")

    print("".join(hidden_word))

    if "_" not in hidden_word:
        print("ПЕРЕМОГА !!!")
        print()
        print(f"Ти вгадав слово - {secret_word}")
        break
