# Input a word or sentence
text = input("Please enter a string: ")

result = ""

# Loop through each character
for ch in text:
    result = result + ch.upper()

print("\nOriginal String =", text)
print("Uppercase String =", result)
