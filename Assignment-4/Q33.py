# Q33: Write a function that accepts a list as an argument and returns its largest element.
# Assignment 4 - Q33: Pass a list to a function and find its largest element

def find_largest(values):
    if not values:
        return None

    largest = values[0]
    for value in values:
        if value > largest:
            largest = value
    return largest

numbers = [int(value) for value in input("Enter numbers separated by spaces: ").split()]
result = find_largest(numbers)

if result is None:
    print("The list is empty.")
else:
    print("Largest element:", result)
