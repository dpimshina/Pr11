s1 = input("Введите первую строку: ")
s2 = input("Введите вторую строку: ")
s3 = input("Введите третью строку: ")
result = ""
for symbol in s1 + s2 + s3:
    # symbol in s1 → даёт True или False (True = 1, False = 0).
    count = (symbol in s1) + (symbol in s2) + (symbol in s3)
    if count == 1 and symbol not in result:
        result += symbol
print("Символы только в одной строке:", result)