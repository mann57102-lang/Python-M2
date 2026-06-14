print("Select your food category:")
print("1. Pizza")
print("2. Burger")

# Take input of number 1 or 2
choice = int(input("Enter your choice: "))

# User entering option 1
if choice == 1:
    print("What type of Pizza?")
    print("1. Margherita")
    print("2. Farmhouse")

    choice2 = int(input("Enter your choice: "))

    if choice2 == 1:
        print("You have selected Margherita Pizza")
    else:
        print("You have selected Farmhouse Pizza")

# User entering option 2
elif choice == 2:
    print("What type of Burger?")
    print("1. Veg Burger")
    print("2. Cheese Burger")

    choice3 = int(input("Enter your choice: "))

    if choice3 == 1:
        print("You have selected Veg Burger")
    else:
        print("You have selected Cheese Burger")

# Invalid choice
else:
    print("Wrong choice!")
