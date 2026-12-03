# Q27: Write a program to access the first, last and middle elements of a list.
# Assignment 3 - Q27: Display first, last and middle elements of a list

numbers = [10, 20, 30, 40, 50, 60, 70]

print("List:", numbers)
print("First element:", numbers[0])
print("Last element:", numbers[-1])

middle_index = len(numbers) // 2
print("Middle element:", numbers[middle_index])
