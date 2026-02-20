text = input("Введите текст: ")
if len(text) == 0:
    print(0)
else:
    # Максимальное количество одинаковых символов подряд.
    max_count = 1
    # Текущая последовательность одинаковых символов.
    current_count = 1
    for i in range(1, len(text)):
        if text[i] == text[i - 1]:
            current_count += 1
            if current_count > max_count:
                max_count = current_count
        else:
            current_count = 1
    print("Максимум одинаковых символов подряд:", max_count)