mb = int(input("Введіть число в мегабайтах: "))
choice = input("Введіть напрямок переведення (B або KB): ")

if choice == "B":
    print(mb * 1024 * 1024, "байт")
elif choice == "KB":
    print(mb * 1024, "кілобайт")
else:
    print("Невірний вибір")
