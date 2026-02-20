text = input("Введите текст: ")
letters = ""
for symbol in text:
    # Метод .isalpha() возвращает True, если символ — буква.
    if symbol.isalpha():
        # Метод .lower() делает букву маленькой.
        symbol_lower = symbol.lower()
        if symbol_lower not in letters:
            letters += symbol_lower
print("Количество различных букв:", len(letters))