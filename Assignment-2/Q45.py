# Q45: Write a program to demonstrate the use of the break statement in a loop.
for number in range(1, 11):
    if number == 6:
        print("Loop stopped at", number)
        break
    print(number)
