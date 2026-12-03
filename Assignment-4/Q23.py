# Q23: Write a function to calculate the average of a list of numbers. <PARSED TEXT FOR PAGE: 6 / 8>
# Assignment 4 - Q23: Calculate average of list elements using a function

def calculate_average(numbers):
    if not numbers:
        return None
    return sum(numbers) / len(numbers)

values = [float(value) for value in input("Enter numbers separated by spaces: ").split()]
average = calculate_average(values)

if average is None:
    print("The list is empty.")
else:
    print("Average:", average)
