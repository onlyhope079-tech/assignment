# Q35: Write a program to sort a list in ascending and descending order.
# Assignment 3 - Q35: Sort a list in ascending and descending order

numbers = [int(value) for value in input("Enter numbers separated by spaces: ").split()]

ascending = sorted(numbers)
descending = sorted(numbers, reverse=True)

print("Ascending order:", ascending)
print("Descending order:", descending)
