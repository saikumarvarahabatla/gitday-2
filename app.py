text = input("Enter a word: ")

# Reverse the string
reversed_text = text[::-1]

# Check if original and reversed strings are same
if text == reversed_text:
    print("It is a palindrome")
else:
    print("It is not a palindrome")
    