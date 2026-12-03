# Name: U K Prajapati
# Assignment 2 - Q28: Vowel or consonant

character = input("Enter a single alphabet: ").lower()

if len(character) != 1 or not character.isalpha():
    print("Please enter exactly one alphabet.")
elif character in "aeiou":
    print("Vowel")
else:
    print("Consonant")
