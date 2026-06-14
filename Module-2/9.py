# Take input from the user
num = int(input("Enter a number: "))

# Initialize variables
reverse = 0
temp = num

# Reverse the number
while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp //= 10

# Display the result
if num == reverse:
    print(num, "is a Palindrome number")
else:
    print(num, "is not a Palindrome number")
