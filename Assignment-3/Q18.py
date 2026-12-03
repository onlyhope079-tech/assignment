# Assignment 3 - Q18: Find the longest word in a sentence

sentence = input("Enter a sentence: ")
words = sentence.split()

if words:
    longest = max(words, key=len)
    print("Longest word:", longest)
    print("Length:", len(longest))
else:
    print("No words were entered.")
