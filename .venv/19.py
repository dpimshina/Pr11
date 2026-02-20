vowels = "аеёиоуыэюя"
text = input("Введите текст: ")
width = int(input("Введите ширину: "))
words = text.split()
line = ""
for word in words:
    if len(word) > width:
        for i in range(1, len(word)):
            if word[i] in vowels:
                print(word[:i + 1] + "-")
                word = word[i + 1:]
                break
    if len(line) + len(word) + 1 <= width:
        line += word + " "
    else:
        print(line.strip())
        line = word + " "
if line:
    print(line.strip())