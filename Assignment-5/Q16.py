# Q16: Write a program to demonstrate the difference between write mode and append mode.
# Assignment 5 - Q16: Demonstrate the difference between write and append modes

file_name = "mode_demo.txt"

with open(file_name, "w") as file:
    file.write("This content is written using write mode.\n")

with open(file_name, "a") as file:
    file.write("This content is added using append mode.\n")

with open(file_name, "r") as file:
    print(file.read())
