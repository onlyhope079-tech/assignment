# Assignment 3 - Q26: Create a list of ten numbers

numbers = []

for i in range(10):
    number = int(input(f"Enter number {i + 1}: "))
    numbers.append(number)

print("List:", numbers)
