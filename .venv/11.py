line = input("Введите города через пробел: ")
cities = line.split()
winner = ""
for i in range(1, len(cities)):
    prev_city = cities[i - 1]
    curr_city = cities[i]
    last_letter = prev_city[-1].lower()
    first_letter = curr_city[0].lower()
    if last_letter != first_letter:
        # Нарушил правила.
        if i % 2 != 0:
            # Вася нарушил (нечётный ход - Вася).
            winner = "Петя"
        else:
            # Петя нарушил.
            winner = "Вася"
        break
if winner == "":
    # Никто не нарушил, выиграл тот кто назвал последним.
    if len(cities) % 2 != 0:
        winner = "Петя"
    else:
        winner = "Вася"
print("Победитель:", winner)