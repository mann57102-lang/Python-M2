# Take input of a word
word = input("Please enter a word: ")

i = 0
count = 0

# Loop to find the number of vowels
while i < len(word):

    if word[i] in "aeiouAEIOU":
        count = count + 1

    i = i + 1

# Display the result
print("The total number of vowels =", count)
