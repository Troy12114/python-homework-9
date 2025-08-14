
first_name = "Иван"
last_name = "Петров"
full_name = first_name + " " + last_name
print("Полное имя:", full_name)
print("Повторение:", "Привет" * 3)
user_input = input("Введите строку: ")
print("Длина строки:", len(user_input))
s = "Программирование"
print("Первый символ:", s[0])
print("Последний символ:", s[-1])
s2 = "abcdefgh"
print("Срез 'cde':", s2[2:5])
print("Срез 'fgh':", s2[5:8])
s3 = "PyThOn"
print("Верхний регистр:", s3.upper())
print("Нижний регистр:", s3.lower())
s4 = "Я люблю Java!"
new_s4 = s4.replace("Java", "Python")
print("После замены:", new_s4)
s5 = "Яблоко,Груша,Апельсин"
fruits = s5.split(",")
print("Список фруктов:", fruits)
s6 = "Hello, World!"
contains_world = "World" in s6
print("Содержит 'World':", contains_world)