# Assignment 4 - Q20: Reverse a string using a function

def reverse_string(text):
    reversed_text = ""
    for character in text:
        reversed_text = character + reversed_text
    return reversed_text

value = input("Enter a string: ")
print("Reversed string:", reverse_string(value))
