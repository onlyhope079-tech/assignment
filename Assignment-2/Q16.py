# Q16: Write a program to demonstrate left-shift and right-shift operators.
number = int(input("Enter an integer: "))
positions = int(input("Enter number of positions to shift: "))

print("Left shift:", number << positions)
print("Right shift:", number >> positions)
