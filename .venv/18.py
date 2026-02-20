text = input("Введите текст: ")
width = int(input("Введите ширину: "))
words = text.split()
line = ""
for word in words:
    if len(line) + len(word) + 1 <= width:
        line += word + " "
    else:
        # .strip() удаляет начальные и конечные символы из строки.
        print(line.strip())
        line = word + " "
if line:
    print(line.strip())