# Assignment 3 - Q25: Compare strings without considering case

first = input("Enter first string: ")
second = input("Enter second string: ")

if first.casefold() == second.casefold():
    print("Both strings are equal (case-insensitive).")
else:
    print("The strings are different.")
