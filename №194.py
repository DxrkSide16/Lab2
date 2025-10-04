x1 = int(input("x1: "))
y1 = int(input("y1: "))
x2 = int(input("x2: "))
y2 = int(input("y2: "))

dx = (x1 - x2)
dy = (y1 - y2)

if (dx == 2 and dy == 1) or (dx == 1 and dy == 2):
    print("Yes")
else:
    print("No")

