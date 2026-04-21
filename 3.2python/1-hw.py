import os
os.system("clear")

x = int(input("Sonni kiriting: "))

a = 0

for i in range(1, x+1):
    print(i, end=" ")
    a = a + i
print()
print(f"Yeg'indisi: {a}")    