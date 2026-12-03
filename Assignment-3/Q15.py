# Q15: Write a program to replace a particular word in a sentence using string methods.
# Assignment 3 - Q15: Replace a word in a string

text = input("Enter a sentence: ")
old_word = input("Enter the word to replace: ")
new_word = input("Enter the new word: ")

print("Modified sentence:", text.replace(old_word, new_word))
