# Q28: Write a program to check whether a character is a vowel or consonant.
character = input("Enter a single alphabet: ").lower()

if len(character) != 1 or not character.isalpha():
    print("Please enter exactly one alphabet.")
elif character in "aeiou":
    print("Vowel")
else:
    print("Consonant")
