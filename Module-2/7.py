# Input the value
n = int(input("Enter a number: "))

factorial = 1   # initialize
i = 1           # initialize

while i <= n:   # loop will run from 1 to n
    factorial = factorial * i
    i = i + 1

print("\nFactorial =", factorial)
