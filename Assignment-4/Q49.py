# Q49: Write a program to create a user-defined module for student marks calculation and use it in another Python program.
# Assignment 4 - Q49: Import a module to calculate student marks

import student_marks

marks = [float(value) for value in input("Enter marks separated by spaces: ").split()]

print("Total marks:", student_marks.calculate_total(marks))
print("Average marks:", student_marks.calculate_average(marks))
