# Name: U K Prajapati
# Assignment 2 - Q37: Count digits in an integer

number = abs(int(input("Enter an integer: ")))

if number == 0:
    count = 1
else:
    count = 0
    while number > 0:
        count += 1
        number //= 10

print("Number of digits:", count)
