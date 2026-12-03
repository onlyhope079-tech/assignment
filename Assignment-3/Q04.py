# Assignment 3 - Q4: Reverse a string without using reverse()

text = input("Enter a string: ")
reversed_text = ""

for character in text:
    reversed_text = character + reversed_text

print("Reversed string:", reversed_text)
