# Q17: Write a program to copy the contents of one text file into another file.
# Assignment 5 - Q17: Copy the contents of one file into another

source_file = "source.txt"
destination_file = "copy.txt"

try:
    with open(source_file, "x") as file:
        file.write("This is the content of the source file.\n")
except FileExistsError:
    pass

with open(source_file, "r") as source:
    content = source.read()

with open(destination_file, "w") as destination:
    destination.write(content)

print("File copied successfully.")
