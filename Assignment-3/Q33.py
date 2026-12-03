# Q33: Write a program to delete an element from a list using the remove() method.
# Assignment 3 - Q33: Remove an element from a list

numbers = [10, 20, 30, 40, 50]
print("Original list:", numbers)

item = int(input("Enter the value to remove: "))

if item in numbers:
    numbers.remove(item)
    print("Updated list:", numbers)
else:
    print("Element not found.")
