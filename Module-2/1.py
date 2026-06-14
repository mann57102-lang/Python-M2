# Take input whether the employee completed a special project
special_project = input(
    "Did you complete a special project? (Y/N): ").strip().upper()

# Checking the user input and predicting output accordingly
if special_project == 'Y':   # Condition 1
    print("You are eligible for a bonus")
else:
    # Take input of performance score
    score = int(input("Enter the employee performance score: "))

    if score >= 80:   # Condition 2
        print("Bonus Eligible")
    else:
        print("Not Eligible for Bonus")
