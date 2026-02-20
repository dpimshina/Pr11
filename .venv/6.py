sentence = input("Введите предложение: ")
words = sentence.split()
# .join() - соединяем слова обратно в строку через пробел.
result = " ".join(words[::-1])
print(result)