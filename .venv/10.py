sentence = input("Введите предложение: ")
words = sentence.split()
first_word = words[0]
for word in words:
    # set() - удаляет повторы.
    if word != first_word and len(set(word)) == len(word):
        print(word)