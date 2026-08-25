num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")

// new code 
    n = int(input("Enter number of terms: "))

a = 0
b = 1

for i in range(n):
    print(a)
    a, b = b, a + b