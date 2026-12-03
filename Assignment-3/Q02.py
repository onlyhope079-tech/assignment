# Q2: Write a program to count the number of vowels in a given string.
# Assignment 3 - Q2: Count vowels in a string

text = input("Enter a string: ")
vowel_count = 0

for character in text.lower():
    if character in "aeiou":
        vowel_count += 1

print("Number of vowels:", vowel_count)
