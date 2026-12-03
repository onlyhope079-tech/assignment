# Q43: Write a program to print a multiplication table from 1 to 10 using nested loops.
for number in range(1, 11):
    print("Table of", number)
    for multiplier in range(1, 11):
        print(number, "x", multiplier, "=", number * multiplier)
    print()
