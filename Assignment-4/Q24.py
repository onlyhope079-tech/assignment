# Q24: Write a function to count vowels in a given string.
# Assignment 4 - Q24: Count vowels in a string using a function

def count_vowels(text):
    count = 0
    for character in text.lower():
        if character in "aeiou":
            count += 1
    return count

value = input("Enter a string: ")
print("Number of vowels:", count_vowels(value))
