# Q42: Write a program to print the following number pattern using nested loops: 1 / 12 / 123 / 1234 / 12345.
for row in range(1, 6):
    for number in range(1, row + 1):
        print(number, end="")
    print()
