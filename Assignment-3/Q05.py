# Assignment 3 - Q5: Check whether a string is a palindrome

text = input("Enter a string: ")
cleaned_text = text.lower().replace(" ", "")

if cleaned_text == cleaned_text[::-1]:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")
