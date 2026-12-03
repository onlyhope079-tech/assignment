# Q31: Write a program to insert an element at a specified position in a list.
# Assignment 3 - Q31: Insert an element at a given position

numbers = [10, 20, 30, 40, 50]
print("Original list:", numbers)

item = int(input("Enter the element to insert: "))
position = int(input("Enter the index position: "))

if 0 <= position <= len(numbers):
    numbers.insert(position, item)
    print("Updated list:", numbers)
else:
    print("Invalid position.")
