# Q42: Write a program to count the frequency of a given element in a list.
# Assignment 3 - Q42: Count frequency of each element in a list

numbers = [int(value) for value in input("Enter numbers separated by spaces: ").split()]

for item in dict.fromkeys(numbers):
    print(item, "occurs", numbers.count(item), "time(s)")
