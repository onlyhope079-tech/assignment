# Q26: Write a program to demonstrate opening a file in append and read mode (a+).
# Assignment 5 - Q26: Demonstrate a+ mode

file_name = "aplus_mode.txt"

with open(file_name, "a+") as file:
    file.write("New content added using a+ mode.\n")
    file.seek(0)
    print(file.read())
