text = input("Введите текст: ")
count = 0
# correct - флаг (переменная-переключатель).
correct = True
for char in text:
    if char == '(':
        count += 1
    elif char == ')':
        count -= 1
    if count < 0:
        correct = False
        break
if count != 0:
    correct = False
if correct:
    print("Скобки расставлены правильно")
else:
    print("Скобки расставлены неправильно")