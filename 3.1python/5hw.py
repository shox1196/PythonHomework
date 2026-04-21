import os
os.system("clear")

a = int(input("3 xonali son kiriting: "))

b = a // 100

c = (a // 10) % 10

d = a % 10

x = ((d * 10) + c) * 10 + b 

print(f"Javob: {x}")