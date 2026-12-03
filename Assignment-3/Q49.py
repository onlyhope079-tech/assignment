# Q49: Write a program to demonstrate tuple immutability and create a modified tuple using concatenation.
# Assignment 3 - Q49: Demonstrate tuple immutability

values = (10, 20, 30)
print("Original tuple:", values)

# Tuple elements cannot be changed directly.
# A new tuple can be created using concatenation.
values = values + (40,)
print("New tuple after concatenation:", values)
