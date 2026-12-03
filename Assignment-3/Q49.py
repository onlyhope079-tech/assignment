# Assignment 3 - Q49: Demonstrate tuple immutability

values = (10, 20, 30)
print("Original tuple:", values)

# Tuple elements cannot be changed directly.
# A new tuple can be created using concatenation.
values = values + (40,)
print("New tuple after concatenation:", values)
