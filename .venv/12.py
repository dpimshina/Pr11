# Модуль. Проверяет является ли слово ключевым словом Python.
import keyword
name = input("Введите строку: ")
# .isidentifier() проверяет корректное ли имя переменной.
# keyword.iskeyword(name) проверяет — является ли слово ключевым.
if name.isidentifier() and not keyword.iskeyword(name):
    print("Может быть именем")
else:
    print("Не может быть именем")