# Name: U K Prajapati
# Assignment 2 - Q38: Sum of digits of a number

number = abs(int(input("Enter an integer: ")))
total = 0

while number > 0:
    total += number % 10
    number //= 10

print("Sum of digits:", total)
