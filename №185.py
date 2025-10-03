a = int(input("Введіть a: "))
b = int(input("Введіть b: "))
c = int(input("Введіть c: "))

if a > b:
    a, b = b, a

if b > c:
    b, c = c, b

if a > b:
    a, b = b, a

print(a, b, c)
