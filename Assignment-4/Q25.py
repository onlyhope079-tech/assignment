# Q25: Write a function to find the length of a string without using the len() function.
# Assignment 4 - Q25: Find string length without using len()

def string_length(text):
    count = 0
    for character in text:
        count += 1
    return count

value = input("Enter a string: ")
print("Length of string:", string_length(value))
