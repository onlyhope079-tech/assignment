# Q50: Write a program to create two sets and perform union, intersection, difference and symmetric difference operations.
first = {1, 2, 3, 4, 5}
second = {4, 5, 6, 7, 8}

print("First set:", sorted(first))
print("Second set:", sorted(second))
print("Union:", sorted(first | second))
print("Intersection:", sorted(first & second))
print("Difference (first - second):", sorted(first - second))
print("Symmetric difference:", sorted(first ^ second))
