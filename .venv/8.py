sentence = input("Введите предложение: ")
words = sentence.split()
for i in range(len(words)):
    for j in range(len(words) - 1):
        if len(words[j]) > len(words[j + 1]):
            # Меняем местами
            temp = words[j]
            words[j] = words[j + 1]
            words[j + 1] = temp
print(" ".join(words))