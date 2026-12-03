# Q43: Write a program to find the index of a specified element in a list.
# Assignment 3 - Q43: Find the index of an element in a list

numbers = [10, 20, 30, 40, 50]
print("List:", numbers)

item = int(input("Enter element to search: "))

if item in numbers:
    print("Index:", numbers.index(item))
else:
    print("Element not found.")
