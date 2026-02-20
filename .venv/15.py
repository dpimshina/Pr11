secret = input()
# Скрываем ввод.
print("\n" * 25)
attempts = 10
while attempts > 0:
    guess = input()
    attempts -= 1
    bulls = 0
    cows = 0
    for i in range(4):
        if guess[i] == secret[i]:
            bulls += 1
        elif guess[i] in secret:
            cows += 1
    print("Быков:", bulls, "Коров:", cows)
    if bulls == 4:
        print("Победа!")
        break
if attempts == 0 and bulls != 4:
    print("Проигрыш!")