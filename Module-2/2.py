# Take input of water consumption from the user
liters = int(input("Please enter Water Consumption (in liters): "))

# Check conditions and calculate water bill

# For consumption less than 100 liters
if liters < 100:
    amount = liters * 1.50
    service_charge = 20

# For consumption between 100 and 200 liters
elif liters <= 200:
    amount = 150 + ((liters - 100) * 2.00)
    service_charge = 30

# For consumption between 200 and 400 liters
elif liters <= 400:
    amount = 150 + 200 + ((liters - 200) * 3.50)
    service_charge = 40

# For consumption above 400 liters
else:
    amount = 150 + 200 + 700 + ((liters - 400) * 5.00)
    service_charge = 60

# Calculate total bill
total = amount + service_charge

print("\nWater Bill = %.2f" % total)
