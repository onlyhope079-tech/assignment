# Q30: Write a program to count the number of even and odd elements in a list.
# Assignment 3 - Q30: Count even and odd numbers in a list

numbers = [int(value) for value in input("Enter numbers separated by spaces: ").split()]
even_count = 0
odd_count = 0

for number in numbers:
    if number % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print("Even numbers:", even_count)
print("Odd numbers:", odd_count)
