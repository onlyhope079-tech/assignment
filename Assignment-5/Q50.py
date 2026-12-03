# Assignment 5 - Q50: Create, write, read, close and delete a sample file

import os

file_name = "complete_file_handling_sample.txt"

# This program creates and deletes only its own dedicated sample file.
file = open(file_name, "w")
file.write("Demonstration of file handling operations.")
file.close()
print("File closed:", file.closed)

file = open(file_name, "r")
print("File content:", file.read())
file.close()

if os.path.isfile(file_name):
    os.remove(file_name)
    print("Sample file deleted successfully.")
