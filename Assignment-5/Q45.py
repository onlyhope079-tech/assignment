# Assignment 5 - Q45: Create a directory using os.mkdir()

import os

directory_name = "sample_directory"

if not os.path.exists(directory_name):
    os.mkdir(directory_name)
    print("Directory created successfully.")
else:
    print("Directory already exists.")
