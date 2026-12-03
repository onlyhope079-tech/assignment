# Q26: Write a program to create a list of 10 numbers and display all its elements.
numbers = []

for index in range(10):
    while True:
        try:
            value = int(input(f"Enter number {index + 1}: "))
            numbers.append(value)
            break
        except ValueError:
            print("Please enter a whole number.")

print("List:", numbers)
print("Total:", sum(numbers))
print("Average:", sum(numbers) / len(numbers))
