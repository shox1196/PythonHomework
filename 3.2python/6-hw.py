import os
os.system("clear")

x = int(input("Son kiriting: "))

while x > 0:
    print(x % 10, end="")
    x //= 10
print()