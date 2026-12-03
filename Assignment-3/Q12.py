# Q12: Write a program to find the first and last occurrence of a character using string methods.
# Assignment 3 - Q12: Find first and last occurrence of a character

text = input("Enter a string: ")
character = input("Enter a character to search: ")

first = text.find(character)
last = text.rfind(character)

if first == -1:
    print("Character not found.")
else:
    print("First occurrence index:", first)
    print("Last occurrence index:", last)
