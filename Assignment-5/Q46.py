# Q46: Write a program to display all filenames present in a specified directory.
# Assignment 5 - Q46: List file names in the current directory

import os

for name in os.listdir("."):
    if os.path.isfile(name):
        print(name)
