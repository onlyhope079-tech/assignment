# Assignment 5 - Q5: Read all lines using readlines()

file_name = "sample.txt"

try:
    with open(file_name, "x") as file:
        file.write("Apple\nBanana\nMango\n")
except FileExistsError:
    pass

with open(file_name, "r") as file:
    lines = file.readlines()

print(lines)
