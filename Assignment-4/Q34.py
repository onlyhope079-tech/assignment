# Q34: Write a function that accepts a string and returns the number of uppercase and lowercase characters.
# Assignment 4 - Q34: Count uppercase and lowercase letters using a function

def count_case(text):
    upper = 0
    lower = 0

    for character in text:
        if character.isupper():
            upper += 1
        elif character.islower():
            lower += 1

    return upper, lower

value = input("Enter a string: ")
uppercase, lowercase = count_case(value)

print("Uppercase letters:", uppercase)
print("Lowercase letters:", lowercase)
