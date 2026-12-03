# Q41: Write a program to print the following pattern using nested loops: * / ** / *** / **** / *****.
for row in range(1, 6):
    for column in range(row):
        print("*", end="")
    print()
