# Take input
print("Half Pyramid Pattern of Numbers:")
n = int(input("Enter the number of rows: "))

# Outer loop to handle rows
for i in range(n):

    # Inner loop to handle columns
    for j in range(i + 1):

        # Display numbers
        print(j + 1, end=" ")

    print()
