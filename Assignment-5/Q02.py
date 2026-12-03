# Q2: Write a program to read the entire contents of a file using the read() function.
# Assignment 5 - Q2: Read the complete contents of a file using read()

file_name = "sample.txt"

try:
    with open(file_name, "x") as file:
        file.write("Python makes file handling simple.\n")
except FileExistsError:
    pass

with open(file_name, "r") as file:
    print(file.read())
