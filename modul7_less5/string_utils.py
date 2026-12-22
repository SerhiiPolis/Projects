def delete_symbol(text: str) -> str:
    symbols = [",", ".", "?", "!", ";", ":"]

    for symbol in text:
        if symbol in symbols:
            text = text.replace(symbol, "")

    return text


# text = input("Введіть текст:")
# print(delete_symbol(text))


def calculate_letters(text: str) -> int:
    letters = ["a", "e", "y", "u", "i", "o"]
    count = 0

    for letter in text.lower():
        if letter in letters:
            count += 1

    return count


def palindrom(text: str):
    text.lower()
    text.replace(" ", "")
    if text == text[::-1]:
        print("Це паліндром")
    else:
        print("Це не палінром")


# print(f"У тексті {calculate_letters(text)} голосних")
def main():
    text = input("Введіть текст:")

    print(delete_symbol(text))

    print(f"У тексті {calculate_letters(text)} голосних")

    palindrom(text)


if __name__ == "__main__":
    main()
