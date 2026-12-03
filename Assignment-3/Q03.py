# Q3: Write a program to count vowels and consonants separately in a string. <PARSED TEXT FOR PAGE: 4 / 8>
# Assignment 3 - Q3: Count vowels and consonants separately

text = input("Enter a string: ")
vowels = 0
consonants = 0

for character in text.lower():
    if character.isalpha():
        if character in "aeiou":
            vowels += 1
        else:
            consonants += 1

print("Vowels:", vowels)
print("Consonants:", consonants)
