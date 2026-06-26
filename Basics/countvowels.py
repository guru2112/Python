name=input("Enter your name: ")
LOWER = name.lower()
count1 = LOWER.count('a') + LOWER.count('e') + LOWER.count('i') + LOWER.count('o') + LOWER.count('u')
print("Total Vowels on string: ", count1)