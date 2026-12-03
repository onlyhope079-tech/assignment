# Assignment 3 - Q42: Count frequency of each element in a list

numbers = [int(value) for value in input("Enter numbers separated by spaces: ").split()]

for item in dict.fromkeys(numbers):
    print(item, "occurs", numbers.count(item), "time(s)")
