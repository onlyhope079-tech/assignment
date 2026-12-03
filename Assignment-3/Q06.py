# Q6: Write a program to count uppercase and lowercase characters in a string.
# Assignment 3 - Q6: Count uppercase and lowercase letters

text = input("Enter a string: ")
upper_count = 0
lower_count = 0

for character in text:
    if character.isupper():
        upper_count += 1
    elif character.islower():
        lower_count += 1

print("Uppercase letters:", upper_count)
print("Lowercase letters:", lower_count)
