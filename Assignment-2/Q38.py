# Q38: Write a program to calculate the sum of digits of a given number.
number = abs(int(input("Enter an integer: ")))
total = 0

while number > 0:
    total += number % 10
    number //= 10

print("Sum of digits:", total)
