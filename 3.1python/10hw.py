import os
os.system("clear")

x = int(input("4 xonali son kiriting: "))

a = x // 1000
b = (x // 100) % 10
c = (x // 10) % 10
d = x % 10

max = a

if b > max:
    max = b
if c > max:
    max = c
if d > max:
    max = d

print("Eng katta raqam:", max)