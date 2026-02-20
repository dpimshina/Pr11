text = input("Введите текст: ")
# Считаем частоту каждого символа.
for symbol in text:
    count = 0
    for c in text:
        if c == symbol:
            count += 1
    if count == 3:
        print("Символ, встречающийся ровно 3 раза:", symbol)
        # break — прерывает внешний цикл.
        break