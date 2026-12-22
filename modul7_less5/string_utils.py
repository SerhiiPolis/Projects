def delete_symbol(text: str) -> str:
    symbols = [",", ".", "?", "!", ";", ":"]

    for symbol in text:
        if symbol in symbols:
            text = text.replace(symbol, "")

    return text


text = input("Введіть текст:")
print(delete_symbol(text))
