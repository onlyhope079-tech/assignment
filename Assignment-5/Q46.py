# Assignment 5 - Q46: List file names in the current directory

import os

for name in os.listdir("."):
    if os.path.isfile(name):
        print(name)
