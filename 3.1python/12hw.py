import os
os.system("clear")

x = int(input("4 xonali son kiriting: "))

a = x // 1000
b = (x // 100) % 10
c = (x // 10) % 10
d = x % 10

y = ((b * 10 + c) * 10 + d) * 10 + a

print("Javob:", y)