# Take input from user
rows = int(input("Please Enter the Total Number of Rows: "))

print("Number Square Pattern")

# Outer loop for rows
for i in range(1, rows + 1):

    # Inner loop for columns
    for j in range(1, rows + 1):

        # Display result
        print(j, end=" ")

    print()
