# Take two inputs from user
lower = int(input("Enter the lower range: "))
upper = int(input("Enter the upper range: "))

print("Even numbers between", lower, "and", upper, "are:")

# Iterate loop from lower limit to upper limit
for num in range(lower, upper + 1):

    # Check if number is even
    if num % 2 == 0:
        print(num)
