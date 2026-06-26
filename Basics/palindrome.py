name=input("Enter your name: ")
LOWER = name.lower()
reversed_name = LOWER[::-1]
if LOWER == reversed_name:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")
    