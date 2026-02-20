count = 0
while True:
    ticket = input("Введите номер билета: ")
    count += 1
    # Проверка на чётное количество цифр.
    if len(ticket) % 2 != 0:
        # continue - пропустить всё ниже и начать цикл заново.
        continue
    half = len(ticket) // 2
    sum1 = 0
    sum2 = 0
    for i in range(half):
        sum1 += int(ticket[i])
    for i in range(half, len(ticket)):
        sum2 += int(ticket[i])
    if sum1 == sum2:
        print("Счастливый билет! Порядковый номер:", count)
        break