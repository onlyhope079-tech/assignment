# Assignment 5 - Q47: Check whether a path is a file or directory

import os

path = input("Enter a file or directory path: ")

if os.path.isfile(path):
    print("The given path is a file.")
elif os.path.isdir(path):
    print("The given path is a directory.")
else:
    print("The path does not exist.")
