count = 0
name = input("Введите имя: ")
while name != "Александра" :
    name = input("Введите имя: ")
while name != "Левон" :
    count += 1
    name = input("Введите имя"
                 ": ")
print(f"Число людей в очереди {count}")