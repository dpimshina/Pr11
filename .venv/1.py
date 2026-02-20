text = input("Введите текст: ")
# Максимальное количество подряд идущих пробелов.
max_spaces = 0
# Текущая последовательность пробелов.
current_spaces = 0
for symbol in text:
    if symbol == ' ':
        current_spaces += 1
        if current_spaces > max_spaces:
            max_spaces = current_spaces
    else:
        current_spaces = 0
print("Максимум последовательных пробелов:", max_spaces)