# Input an integer value
n = int(input("Enter a number to find its factorial: "))

factorial = 1

# Iterates from 1 to n
for i in range(1, n + 1):
    factorial = factorial * i
    print("\nFactorial =", factorial)
