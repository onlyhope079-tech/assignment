# Q7: Write a program to count the number of digits, alphabets and special characters in a string.
# Assignment 3 - Q7: Count digits, alphabets and special characters

text = input("Enter a string: ")
digits = 0
alphabets = 0
special = 0

for character in text:
    if character.isdigit():
        digits += 1
    elif character.isalpha():
        alphabets += 1
    else:
        special += 1

print("Digits:", digits)
print("Alphabets:", alphabets)
print("Special characters:", special)
