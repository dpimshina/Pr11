hint = input()
word = input()
# \n перевод на новую линию.
print("\n" * 25)
guessed = ["*"] * len(word)
attempts = 10
while attempts > 0:
    print(hint)
    print("".join(guessed))
    choice = input("Буква или слово (0 - буква, 1 - слово)? ")
    if choice == "0":
        letter = input()
        if letter in word:
            for i in range(len(word)):
                if word[i] == letter:
                    guessed[i] = letter
        else:
            attempts -= 1
    else:
        guess_word = input()
        if guess_word == word:
            print("Победа!")
            break
        else:
            attempts -= 1
    if "".join(guessed) == word:
        print("Победа!")
        break
else:
    print("Проигрыш!")