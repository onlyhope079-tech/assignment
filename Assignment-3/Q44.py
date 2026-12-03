# Q44: Write a program to copy one list into another and demonstrate the difference between copy() and direct assignment.
# Assignment 3 - Q44: Demonstrate copy and assignment in lists

original = [10, 20, 30]
assigned = original
copied = original.copy()

assigned.append(40)
print("Original after changing assigned list:", original)
print("Assigned list:", assigned)
print("Copied list (independent copy):", copied)
