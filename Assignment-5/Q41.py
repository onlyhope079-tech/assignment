# Assignment 5 - Q41: Check whether a file exists

import os

file_name = "existence_sample.txt"

try:
    with open(file_name, "x") as file:
        file.write("Sample file for checking existence.")
except FileExistsError:
    pass

if os.path.exists(file_name):
    print("The file exists.")
else:
    print("The file does not exist.")
